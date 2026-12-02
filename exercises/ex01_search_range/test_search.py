from exercises.ex01_search_range.search import search_range


def test_found_with_duplicates():
    assert search_range([5, 7, 7, 8, 8, 10], 8) == (3, 4)


def test_found_single_occurrence():
    assert search_range([1, 3, 5, 9], 5) == (2, 2)


def test_not_found_in_middle():
    assert search_range([5, 7, 7, 8, 8, 10], 6) == (-1, -1)


def test_target_larger_than_all():
    assert search_range([1, 2, 3], 4) == (-1, -1)


def test_target_smaller_than_all():
    assert search_range([1, 2, 3], 0) == (-1, -1)


def test_empty_list():
    assert search_range([], 1) == (-1, -1)


def test_all_elements_equal():
    assert search_range([2, 2, 2, 2], 2) == (0, 3)


def test_target_at_both_ends():
    nums = [1, 1, 4, 6, 9, 9, 9]
    assert search_range(nums, 1) == (0, 1)
    assert search_range(nums, 9) == (4, 6)


def test_large_input():
    nums = [i // 3 for i in range(300_000)]  # ทุกค่าซ้ำกัน 3 ครั้ง
    assert search_range(nums, 12_345) == (37_035, 37_037)
