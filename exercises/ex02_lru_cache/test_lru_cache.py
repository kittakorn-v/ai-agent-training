import pytest

from exercises.ex02_lru_cache.lru_cache import LRUCache


def test_put_and_get():
    cache = LRUCache(2)
    cache.put("a", 1)
    cache.put("b", 2)
    assert cache.get("a") == 1
    assert cache.get("b") == 2


def test_get_missing_returns_default():
    cache = LRUCache(2)
    assert cache.get("x") is None
    assert cache.get("x", -1) == -1


def test_evicts_least_recently_used():
    cache = LRUCache(2)
    cache.put("a", 1)
    cache.put("b", 2)
    cache.put("c", 3)  # a ถูกใช้นานที่สุด ต้องถูกลบ
    assert "a" not in cache
    assert cache.get("b") == 2
    assert cache.get("c") == 3
    assert len(cache) == 2


def test_get_counts_as_use():
    cache = LRUCache(2)
    cache.put("a", 1)
    cache.put("b", 2)
    cache.get("a")  # ตอนนี้ b ถูกใช้นานที่สุด
    cache.put("c", 3)
    assert "b" not in cache
    assert cache.get("a") == 1


def test_update_existing_key():
    cache = LRUCache(2)
    cache.put("a", 1)
    cache.put("b", 2)
    cache.put("a", 10)  # อัปเดตค่าและนับเป็นการใช้
    assert cache.get("a") == 10
    assert len(cache) == 2
    assert cache.keys() == ["a", "b"]


def test_update_then_evict():
    cache = LRUCache(2)
    cache.put("a", 1)
    cache.put("b", 2)
    cache.put("a", 10)
    cache.put("c", 3)  # b ถูกใช้นานที่สุด
    assert cache.keys() == ["c", "a"]


def test_keys_order_most_recent_first():
    cache = LRUCache(3)
    cache.put("a", 1)
    cache.put("b", 2)
    cache.put("c", 3)
    cache.get("a")
    assert cache.keys() == ["a", "c", "b"]


def test_contains_does_not_count_as_use():
    cache = LRUCache(2)
    cache.put("a", 1)
    cache.put("b", 2)
    assert "a" in cache
    cache.put("c", 3)  # a ยังเป็นตัวที่ใช้นานที่สุด
    assert "a" not in cache


def test_capacity_one():
    cache = LRUCache(1)
    cache.put("a", 1)
    cache.put("b", 2)
    assert cache.keys() == ["b"]
    assert cache.get("a") is None


@pytest.mark.parametrize("bad", [0, -1])
def test_invalid_capacity(bad):
    with pytest.raises(ValueError):
        LRUCache(bad)


def test_many_operations_stay_consistent():
    cache = LRUCache(100)
    for i in range(1_000):
        cache.put(i, i * i)
    assert len(cache) == 100
    assert cache.keys() == list(range(999, 899, -1))
    assert cache.get(950) == 950 * 950
    assert cache.get(10) is None


def test_none_value_is_distinguished_from_missing():
    cache = LRUCache(2)
    cache.put("a", None)
    assert "a" in cache
    assert cache.get("a", "missing") is None
    assert cache.get("b", "missing") == "missing"


def test_tuple_keys():
    cache = LRUCache(2)
    cache.put((1, 2), "x")
    cache.put((3, 4), "y")
    cache.get((1, 2))
    cache.put((5, 6), "z")  # (3, 4) ถูกใช้นานที่สุด
    assert cache.keys() == [(5, 6), (1, 2)]


def test_get_missing_does_not_change_order():
    cache = LRUCache(2)
    cache.put("a", 1)
    cache.put("b", 2)
    cache.get("x")
    assert cache.keys() == ["b", "a"]


def test_repeated_update_does_not_grow_list():
    cache = LRUCache(2)
    for i in range(5):
        cache.put("a", i)
    assert cache.keys() == ["a"]
    assert len(cache) == 1


@pytest.mark.parametrize("bad", [1.5, "2", None, True])
def test_invalid_capacity_type(bad):
    with pytest.raises(ValueError):
        LRUCache(bad)
