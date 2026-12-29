import pytest
from helpers import make_ratings

from gamerec import paths
from gamerec.split import TEST_START, VALID_START, check_no_leakage, split_by_time


def at(*times):
    return make_ratings([(f"AE{number}", "B1", 5, time) for number, time in enumerate(times)])


def test_a_rating_exactly_at_a_boundary_belongs_to_the_later_part():
    ratings = at(VALID_START - 1, VALID_START, TEST_START - 1, TEST_START)
    train, valid, test = split_by_time(ratings)
    assert train["timestamp_ms"].tolist() == [VALID_START - 1]
    assert valid["timestamp_ms"].tolist() == [VALID_START, TEST_START - 1]
    assert test["timestamp_ms"].tolist() == [TEST_START]


@pytest.mark.parametrize("valid_start, test_start", [(200, 100), (100, 100)])
def test_split_rejects_reversed_or_equal_moments(valid_start, test_start):
    with pytest.raises(ValueError):
        split_by_time(at(50), valid_start, test_start)


def test_leakage_check_accepts_a_clean_split():
    check_no_leakage(at(10, 5), at(30, 11))


def test_leakage_check_catches_one_future_rating():
    with pytest.raises(ValueError):
        check_no_leakage(at(10, 31), at(30, 40))


def test_leakage_check_catches_the_same_moment():
    with pytest.raises(ValueError):
        check_no_leakage(at(10), at(10))


@pytest.mark.parametrize("earlier, later", [([], [20]), ([10], [])])
def test_leakage_check_rejects_empty_data(earlier, later):
    with pytest.raises(ValueError):
        check_no_leakage(at(*earlier), at(*later))


@pytest.mark.skipif(not paths.RATINGS.exists(), reason="the data has not been downloaded yet")
def test_the_downloaded_data_is_split_without_leakage():
    from gamerec.ratings import load_ratings

    ratings = load_ratings(paths.RATINGS)
    parts = split_by_time(ratings)
    assert sum(map(len, parts)) == len(ratings)
    check_no_leakage(parts[0], parts[1])
    check_no_leakage(parts[1], parts[2])
