import pytest

from exercises.ex04_gpu_booking.booking import Booking, find_conflicts, free_slots, merge_intervals


# ---- Booking ----

def test_valid_booking():
    b = Booking("somchai", "gpu-1", 60, 120)
    assert b.end - b.start == 60


@pytest.mark.parametrize(
    "start,end",
    [(120, 60), (60, 60), (-10, 30), (1400, 1500)],
)
def test_invalid_booking_rejected(start, end):
    with pytest.raises(ValueError):
        Booking("somchai", "gpu-1", start, end)


# ---- merge_intervals ----

def test_merge_overlapping():
    assert merge_intervals([(0, 30), (20, 50)]) == [(0, 50)]


def test_merge_touching():
    assert merge_intervals([(60, 120), (120, 180)]) == [(60, 180)]


def test_merge_unsorted_input():
    assert merge_intervals([(60, 120), (0, 30), (120, 180), (100, 150)]) == [(0, 30), (60, 180)]


def test_merge_contained_interval():
    assert merge_intervals([(0, 100), (10, 20)]) == [(0, 100)]


def test_merge_empty():
    assert merge_intervals([]) == []


def test_merge_does_not_modify_input():
    data = [(60, 120), (0, 30)]
    merge_intervals(data)
    assert data == [(60, 120), (0, 30)]


# ---- free_slots ----

def test_free_slots_basic():
    bookings = [
        Booking("a", "gpu-1", 60, 120),
        Booking("b", "gpu-1", 180, 240),
    ]
    assert free_slots(bookings, "gpu-1", 0, 300) == [(0, 60), (120, 180), (240, 300)]


def test_free_slots_ignores_other_gpus():
    bookings = [
        Booking("a", "gpu-1", 60, 120),
        Booking("b", "gpu-2", 0, 300),
    ]
    assert free_slots(bookings, "gpu-1", 0, 300) == [(0, 60), (120, 300)]


def test_free_slots_whole_day_when_no_bookings():
    assert free_slots([], "gpu-1") == [(0, 1440)]


def test_free_slots_overlapping_and_touching_bookings():
    bookings = [
        Booking("a", "gpu-1", 0, 100),
        Booking("b", "gpu-1", 50, 150),
        Booking("c", "gpu-1", 150, 200),
    ]
    assert free_slots(bookings, "gpu-1", 0, 300) == [(200, 300)]


def test_free_slots_min_length():
    bookings = [
        Booking("a", "gpu-1", 60, 120),
        Booking("b", "gpu-1", 130, 240),
    ]
    assert free_slots(bookings, "gpu-1", 0, 300, min_length=30) == [(0, 60), (240, 300)]


def test_free_slots_bookings_outside_window_are_clipped():
    bookings = [
        Booking("a", "gpu-1", 0, 90),
        Booking("b", "gpu-1", 200, 400),
    ]
    assert free_slots(bookings, "gpu-1", 60, 300) == [(90, 200)]


def test_free_slots_fully_booked():
    bookings = [Booking("a", "gpu-1", 0, 1440)]
    assert free_slots(bookings, "gpu-1") == []


# ---- find_conflicts ----

def test_no_conflict_when_touching():
    bookings = [
        Booking("a", "gpu-1", 60, 120),
        Booking("b", "gpu-1", 120, 180),
    ]
    assert find_conflicts(bookings) == []


def test_conflict_same_gpu():
    a = Booking("a", "gpu-1", 60, 120)
    b = Booking("b", "gpu-1", 100, 180)
    assert find_conflicts([b, a]) == [(a, b)]


def test_no_conflict_different_gpus():
    bookings = [
        Booking("a", "gpu-1", 60, 120),
        Booking("b", "gpu-2", 60, 120),
    ]
    assert find_conflicts(bookings) == []


def test_long_booking_conflicts_with_several_later_ones():
    long = Booking("a", "gpu-1", 0, 300)
    b = Booking("b", "gpu-1", 60, 90)
    c = Booking("c", "gpu-1", 120, 150)
    d = Booking("d", "gpu-1", 200, 400)
    result = set(find_conflicts([long, b, c, d]))
    assert result == {(long, b), (long, c), (long, d)}
