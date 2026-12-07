from datetime import date

from habit_tracker.habit import Habit
from habit_tracker.tracker import HabitTracker
from tests.fakes import FakeStorage

TODAY = date(2026, 11, 10)


def D(n):
    return date(2026, 11, n)


def make_tracker():
    habits = [
        Habit(1, "Water", "Health", "daily", [D(9), D(10)]),            # streak 2
        Habit(2, "Read", "Learning", "daily", [D(6), D(7), D(8), D(9), D(10)]),  # streak 5
        Habit(3, "Stretch", "Health", "weekly", []),
        Habit(4, "Vitamins", "Health", "daily", []),                    # streak 0
    ]
    return HabitTracker(FakeStorage(habits))


def names(habits):
    return [h.name for h in habits]


def test_no_filters_returns_all():
    assert len(make_tracker().filter_and_sort(TODAY)) == 4


def test_filter_by_category():
    result = make_tracker().filter_and_sort(TODAY, category="Health")
    assert names(result) == ["Water", "Stretch", "Vitamins"]


def test_category_filter_ignores_case():
    result = make_tracker().filter_and_sort(TODAY, category="learning")
    assert names(result) == ["Read"]


def test_filter_by_frequency():
    result = make_tracker().filter_and_sort(TODAY, frequency="weekly")
    assert names(result) == ["Stretch"]


def test_sort_by_streak_descending_with_weekly_last():
    result = make_tracker().filter_and_sort(TODAY, sort="streak")
    assert names(result) == ["Read", "Water", "Vitamins", "Stretch"]


def test_filter_and_sort_combined():
    result = make_tracker().filter_and_sort(
        TODAY, category="Health", frequency="daily", sort="streak")
    assert names(result) == ["Water", "Vitamins"]


def test_no_match_returns_empty_list():
    assert make_tracker().filter_and_sort(TODAY, category="Finance") == []


def test_categories_are_unique_and_sorted():
    assert make_tracker().categories() == ["Health", "Learning"]