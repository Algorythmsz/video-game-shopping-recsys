import math

import numpy as np
import pytest
import torch

from gamerec.two_tower import TwoTower, in_batch_softmax_loss, recent_history, recommend_unseen


@pytest.fixture
def model():
    torch.manual_seed(0)
    return TwoTower(n_users=5, n_items=9, dim=8, hidden=16)


def test_history_has_only_earlier_likes():
    """Shows how the finished code behaves. Passes from the start."""
    users = np.array([1, 1, 2, 1, 1])
    items = np.array([3, 4, 5, 6, 7])
    times = np.array([10, 20, 20, 30, 30])
    got = recent_history(users, items, times, max_len=2)
    assert got.tolist() == [[0, 0], [0, 3], [0, 0], [3, 4], [3, 4]]


def test_history_mean_ignores_padding(model):
    got = model.history_mean(torch.tensor([[0, 0, 3, 7], [0, 0, 0, 4]]))
    emb = model.item_embedding.weight
    torch.testing.assert_close(got, torch.stack([(emb[3] + emb[7]) / 2, emb[4]]))


def test_empty_history_is_zero_not_nan(model):
    got = model.history_mean(torch.zeros(2, 4, dtype=torch.long))
    assert torch.equal(got, torch.zeros(2, 8))


def test_user_vectors_use_id_and_history(model):
    users = torch.tensor([1, 1, 2])
    history = torch.tensor([[0, 3], [0, 4], [0, 3]])
    got = model.user_vectors(users, history)
    assert got.shape == (3, 8)
    torch.testing.assert_close(got.norm(dim=1), torch.ones(3))
    assert not torch.allclose(got[0], got[1])  # different history
    assert not torch.allclose(got[0], got[2])  # different user


def test_loss_matches_hand_calculation():
    users = torch.tensor([[1.0, 0.0], [0.0, 1.0]])
    items = torch.tensor([[1.0, 0.0], [0.6, 0.8]])
    # score / 0.5 = [[2.0, 1.2], [0.0, 1.6]]
    first = -math.log(math.exp(2.0) / (math.exp(2.0) + math.exp(1.2)))
    second = -math.log(math.exp(1.6) / (math.exp(0.0) + math.exp(1.6)))
    got = in_batch_softmax_loss(users, items, temperature=0.5)
    assert got.item() == pytest.approx((first + second) / 2, abs=1e-5)


def test_a_new_product_is_described_by_its_content():
    """How the finished code behaves. Index 0 means the product has no ID vector, so only its content counts."""
    torch.manual_seed(0)
    model = TwoTower(n_users=5, n_items=9, dim=8, hidden=16, content_dim=3)
    got = model.item_vectors(torch.tensor([0, 0, 4]), torch.tensor([[1.0, 0, 0], [0, 1.0, 0], [1.0, 0, 0]]))
    assert not torch.allclose(got[0], got[1])
    assert not torch.allclose(got[0], got[2])


def test_training_learns_two_taste_groups():
    """A small world where odd users like odd products and even users like even products."""
    torch.manual_seed(0)
    rng = np.random.default_rng(0)
    model = TwoTower(n_users=20, n_items=40, dim=16, hidden=32)
    optimizer = torch.optim.Adam(model.parameters(), lr=0.01)
    for _ in range(150):
        users = rng.integers(1, 21, 64)
        items = rng.integers(0, 20, 64) * 2 + np.where(users % 2, 1, 2)
        user_vecs = model.user_vectors(torch.tensor(users), torch.zeros(64, 1, dtype=torch.long))
        loss = in_batch_softmax_loss(user_vecs, model.item_vectors(torch.tensor(items)), 0.2)
        optimizer.zero_grad()
        loss.backward()
        optimizer.step()
    with torch.no_grad():
        user_vecs = model.user_vectors(torch.arange(1, 21), torch.zeros(20, 1, dtype=torch.long))
        scores = user_vecs @ model.item_vectors(torch.arange(1, 41)).T
    top = scores.topk(5).indices + 1
    same_group = (top % 2) == (torch.arange(1, 21) % 2)[:, None]
    assert same_group.float().mean() > 0.95


ITEMS = np.array([[1.0, 0.0], [0.8, 0.6], [0.6, 0.8], [0.0, 1.0]])


def test_recommend_orders_by_score_and_skips_seen():
    got = recommend_unseen(
        np.array([[1.0, 0.0], [0.0, 1.0]]), ITEMS, ["AE7", "AE8"], np.array(["B0", "B1", "B2", "B3"]), {"AE7": {"B0", "B9"}}, k=2
    )
    assert {user: [product for product, _ in items] for user, items in got.items()} == {"AE7": ["B1", "B2"], "AE8": ["B3", "B2"]}
    assert [score for _, score in got["AE7"]] == pytest.approx([0.8, 0.6])
    assert all(type(p) is str and type(s) is float for items in got.values() for p, s in items)


def test_recommend_fills_k_even_if_top_products_are_seen():
    def products(seen):
        got = recommend_unseen(np.array([[1.0, 0.0]]), ITEMS, ["AE7"], ["B0", "B1", "B2", "B3"], {"AE7": seen}, k=2)
        return [product for product, _ in got["AE7"]]

    assert products({"B0", "B1"}) == ["B2", "B3"]
    assert products({"B0", "B1", "B2"}) == ["B3"]
