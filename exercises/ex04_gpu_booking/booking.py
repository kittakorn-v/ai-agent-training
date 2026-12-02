"""ระบบจอง GPU แบบง่าย: รวมช่วงเวลา หาช่วงว่าง และหาการจองที่ชนกัน

เวลาแทนด้วยจำนวนนาทีนับจากเที่ยงคืน (0 ถึง 1440)
ทุกช่วงเวลาเป็นช่วงครึ่งเปิด [start, end) เช่น (60, 120) คือ 01:00 ถึงก่อน 02:00
ดังนั้นการจอง (60, 120) กับ (120, 180) ติดกันพอดี แต่ไม่ชนกัน
"""

from __future__ import annotations

from dataclasses import dataclass

DAY_START = 0
DAY_END = 24 * 60


@dataclass(frozen=True)
class Booking:
    user: str
    gpu: str
    start: int
    end: int

    # TODO: ตรวจว่า start < end และอยู่ในช่วง [DAY_START, DAY_END] ถ้าไม่ใช่ให้ raise ValueError


def merge_intervals(intervals: list[tuple[int, int]]) -> list[tuple[int, int]]:
    """รวมช่วงเวลาที่ซ้อนกันหรือติดกันพอดี คืนรายการใหม่ที่เรียงตาม start

    ตัวอย่าง: [(60, 120), (0, 30), (120, 180), (100, 150)] -> [(0, 30), (60, 180)]
    """
    merged: list[tuple[int, int]] = []
    for start, end in intervals:
        if merged and start < merged[-1][1]:
            last_start, last_end = merged[-1]
            merged[-1] = (last_start, max(last_end, end))
        else:
            merged.append((start, end))
    return merged


def free_slots(
    bookings: list[Booking],
    gpu: str,
    day_start: int = DAY_START,
    day_end: int = DAY_END,
    min_length: int = 0,
) -> list[tuple[int, int]]:
    """คืนช่วงเวลาว่างของ gpu ที่ระบุ ภายใน [day_start, day_end)

    - ใช้เฉพาะ booking ของ gpu นั้น
    - คืนเฉพาะช่วงที่ยาวอย่างน้อย min_length นาที (และยาวกว่า 0)
    - ผลลัพธ์เรียงตามเวลา

    ตัวอย่าง: gpu-1 ถูกจอง (60, 120) และ (180, 240) ในช่วง [0, 300)
    -> [(0, 60), (120, 180), (240, 300)]
    """
    # TODO: ยังไม่ได้เขียน ใช้ merge_intervals ช่วยได้
    raise NotImplementedError


def find_conflicts(bookings: list[Booking]) -> list[tuple[Booking, Booking]]:
    """คืนทุกคู่ booking ที่ใช้ gpu เดียวกันและเวลาทับกัน

    - แต่ละคู่เรียงเป็น (booking ที่เริ่มก่อน, booking ที่เริ่มทีหลัง)
    - ลำดับของคู่ในผลลัพธ์ไม่สำคัญ
    """
    conflicts: list[tuple[Booking, Booking]] = []
    by_gpu: dict[str, list[Booking]] = {}
    for b in bookings:
        by_gpu.setdefault(b.gpu, []).append(b)

    for items in by_gpu.values():
        items.sort(key=lambda b: b.start)
        for first, second in zip(items, items[1:]):
            if second.start < first.end:
                conflicts.append((first, second))
    return conflicts
