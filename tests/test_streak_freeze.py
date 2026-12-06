from datetime import date

from habit_tracker.excuse import ExcusedPeriod, ExcusePolicy
from habit_tracker.habit import Habit


def D(n):
    return date(2026, 11, n)

VACATION = [ExcusedPeriod(1, D(10), D(12), "Vacation")]

def streak(days, today, periods=VACATION):
    habit = Habit(1, "Water", "Health", "daily", [D(n) for n in days])
    policy = ExcusePolicy()
    return habit.current_streak(today, lambda d: policy.is_excused(d, periods))


def test_excused_days_freeze_streak():
    assert streak([5, 6, 7, 8, 9, 13], D(13)) == 6

def test_today_not_done_streak_still_alive():
    assert streak([5, 6, 7, 8, 9], D(13)) == 5

def test_real_gap_after_excused_period_resets():
    assert streak([5, 6, 7, 8, 9], D(15)) == 0

def test_completion_on_excused_day_counts():
    assert streak([5, 6, 7, 8, 9, 11, 13], D(13)) == 7

def test_without_excuses_gap_still_breaks_streak():
    assert streak([5, 6, 7, 8, 9, 13], D(13), periods=[]) == 1