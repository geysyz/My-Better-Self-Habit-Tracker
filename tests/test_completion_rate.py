from datetime import date

from habit_tracker.excuse import ExcusedPeriod, ExcusePolicy
from habit_tracker.habit import Habit


def D(n):
    return date(2026, 11, n)


def rate(done_days, today, created=D(1), periods=(), frequency="daily"):
    habit = Habit(1, "Water", "Health", frequency, [D(n) for n in done_days], created)
    policy = ExcusePolicy()
    return habit.completion_rate(today, lambda d: policy.is_excused(d, list(periods)))


def test_all_days_done_is_100():
    assert rate(range(1, 11), D(10)) == 100

def test_half_done_is_50():
    assert rate(range(1, 6), D(11)) == 50          # 5 of Nov 1-10; today not over

def test_excused_days_removed_from_denominator():
    vacation = [ExcusedPeriod(1, D(6), D(7), "Trip")]
    assert rate([1, 2, 3, 4], D(11), periods=vacation) == 50   # 4 of 8, not 4 of 10

def test_completion_on_excused_day_still_counts():
    vacation = [ExcusedPeriod(1, D(6), D(7), "Trip")]
    assert rate([1, 2, 3, 4, 6], D(11), periods=vacation) == 56  # 5 of 9

def test_new_habit_with_nothing_to_measure_is_none():
    assert rate([], D(10), created=D(10)) is None

def test_window_that_is_all_excused_is_none():
    trip = [ExcusedPeriod(1, D(6), D(8), "Trip")]
    assert rate([], D(8), created=D(6), periods=trip) is None

def test_weekly_habit_is_none():
    assert rate([1, 2], D(10), frequency="weekly") is None

def test_old_days_outside_window_are_ignored():
    habit = Habit(1, "W", "H", "daily", [date(2026, 11, 30)], date(2026, 9, 1))
    assert habit.completion_rate(date(2026, 11, 30), window=30) == 3  # 1 of 30