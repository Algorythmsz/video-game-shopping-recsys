import math

import numpy as np
import pytest
from ai_fakes import review

from gamerec.ai.formats import ReviewStore
from gamerec.ai.review_search import ReviewSearch, bm25_scores, fuse


def test_bm25_by_hand():
    # N = 2, "coop" in one text, average length 3
    scores = bm25_scores("coop", ["coop coop fun fun", "very hard"])
    idf = math.log(1 + (2 - 1 + 0.5) / (1 + 0.5))
    expected = idf * 2 * 2.5 / (2 + 1.5 * (1 - 0.75 + 0.75 * 4 / 3))
    assert scores == pytest.approx([expected, 0.0])


def test_bm25_rare_words_count_more_and_repeats_in_the_query_do_not():
    texts = ["fun game", "fun split screen", "fun fun"]
    assert np.argmax(bm25_scores("fun split", texts)) == 1
    assert bm25_scores("split split", texts) == pytest.approx(bm25_scores("split", texts))


def test_bm25_prefers_the_shorter_text():
    a, b = bm25_scores("coop", ["coop", "coop and a lot of other words"])
    assert a > b


def test_bm25_with_nothing_to_search():
    assert bm25_scores("coop", []).shape == (0,)
    assert bm25_scores("coop", ["", "!"]).tolist() == [0, 0]


def test_fuse_by_hand():
    # b: 1/62 + 1/61, a: 1/61, c: 1/62
    assert fuse([["a", "b"], ["b", "c"]]) == ["b", "a", "c"]
    # with k = 0: a = 1, b = 1/2 + 1/3, c = 1/3 + 1/2
    assert fuse([["a", "b", "c"], ["x", "c", "b"]], k=0) == ["a", "x", "b", "c"]


def test_fuse_k_changes_the_order():
    lists = [["top", "both"], ["other", "x", "both"]]
    assert fuse(lists, k=0)[0] == "top"
    assert fuse(lists, k=60)[0] == "both"


ROWS = [
    review("r1", "u1", "g1", text="great coop"),
    review("r2", "u2", "g1", text="coop is broken", time=200),
    review("r3", "u3", "g2", text="coop coop coop"),
    review("r4", "u4", "g1", text="lonely", title="No coop"),
    review("r5", "u5", "g1", text="nice music"),
]
VECTORS = {"r1": np.array([1.0, 0.0]), "r2": np.array([0.6, 0.8]), "r5": np.array([0.0, 1.0])}


def searcher(calls=None):
    def embed(texts):
        if calls is not None:
            calls.append(texts)
        return np.array([[0.0, 1.0]])

    return ReviewSearch(ReviewStore(ROWS), VECTORS, embed)


def ids(reviews):
    return [r.review_id for r in reviews]


def test_keyword_search_stays_inside_the_products():
    assert set(ids(searcher().search("coop", ["g1"]))) == {"r1", "r2", "r4"}
    assert ids(searcher().search("coop", ["g2"])) == ["r3"]
    assert searcher().search("coop", ["unknown"]) == []


def test_keyword_search_needs_no_embedding():
    calls = []
    searcher(calls).search("coop", ["g1"])
    assert calls == []


def test_vector_search_skips_reviews_without_a_vector():
    calls = []
    assert ids(searcher(calls).search("melody", ["g1"], mode="vector")) == ["r5", "r2", "r1"]
    assert calls == [["melody"]]


def test_both_fuses_the_complete_lists():
    # keyword: r5 only. vector: r5, r2, r1
    assert ids(searcher().search("music", ["g1"], k=2, mode="both")) == ["r5", "r2"]
    # r4 has no vector, r5 no keyword. The reviews found by both ways win
    assert set(ids(searcher().search("coop", ["g1"], k=2, mode="both"))) == {"r1", "r2"}


def test_second_place_in_both_lists_beats_one_first_place():
    rows = [review("word", text="coop coop"), review("vector", text="split"), review("two", text="coop and more words")]
    vectors = {"vector": np.array([0.0, 1.0]), "two": np.array([0.6, 0.8])}
    search = ReviewSearch(ReviewStore(rows), vectors, lambda texts: np.array([[0.0, 1.0]]))
    assert ids(search.search("coop", ["g1"], k=1, mode="both")) == ["two"]
    # on a tie the keyword list comes first
    assert ids(search.search("coop", ["g1"], mode="both")) == ["two", "word", "vector"]


@pytest.mark.parametrize("mode", ["keyword", "vector", "both"])
def test_the_answer_stays_hidden_in_every_mode(mode):
    found = searcher().search("coop music", ["g1"], mode=mode, before_ms=200, hide=("u1", "g1"))
    assert not {"r1", "r2"} & set(ids(found))
    assert "r5" in ids(found)


def test_filtering_happens_before_the_top_k_is_cut():
    rows = [review(f"late{i}", f"u{i}", text="coop", time=500) for i in range(9)] + [
        review("old", text="some coop fun")
    ]
    assert ids(ReviewSearch(ReviewStore(rows)).search("coop", ["g1"], k=1, before_ms=200)) == ["old"]


def test_hidden_reviews_do_not_influence_the_word_statistics():
    old = [review("a", text="coop fun"), review("b", "u2", text="fun fun")]
    late = [review(f"late{i}", f"u{i}", text="fun", time=500) for i in range(20)]
    alone = ReviewSearch(ReviewStore(old)).search("coop fun", ["g1"])
    mixed = ReviewSearch(ReviewStore(late + old)).search("coop fun", ["g1"], before_ms=200)
    assert ids(alone) == ids(mixed)
