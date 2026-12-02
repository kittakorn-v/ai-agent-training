"""หาตำแหน่งแรกและตำแหน่งสุดท้ายของค่าที่ต้องการใน list ที่เรียงจากน้อยไปมาก"""

from __future__ import annotations


def _lower_bound(nums: list[int], target: int) -> int:
    """คืน index ของสมาชิกตัวแรกที่ >= target (ถ้าไม่มี คืน len(nums))"""
    lo, hi = 0, len(nums)
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] < target:
            lo = mid + 1
        else:
            hi = mid
    return lo


def _upper_bound(nums: list[int], target: int) -> int:
    """คืน index ของสมาชิกตัวแรกที่ > target (ถ้าไม่มี คืน len(nums))"""
    lo, hi = 0, len(nums)
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] <= target:
            lo = mid + 1
        else:
            hi = mid
    return lo


def search_range(nums: list[int], target: int) -> tuple[int, int]:
    """คืน (index แรก, index สุดท้าย) ของ target ใน nums

    - nums เรียงจากน้อยไปมาก และอาจมีค่าซ้ำ
    - ถ้าไม่พบ target คืน (-1, -1)
    - ต้องทำงานใน O(log n)
    """
    left = _lower_bound(nums, target)
    if left == len(nums) or nums[left] != target:
        return (-1, -1)
    right = _upper_bound(nums, target) - 1
    return (left, right)