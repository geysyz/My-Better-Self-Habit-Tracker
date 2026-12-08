from datetime import date

from app import create_app
from habit_tracker.habit import Habit
from habit_tracker.tracker import HabitTracker
from tests.fakes import FakeStorage
from habit_tracker.habit import Habit


def make_client():
    app = create_app(HabitTracker(FakeStorage()), today_fn=lambda: date(2026, 11, 10))
    app.config["TESTING"] = True
    return app.test_client()

def make_client_with(habits):
    app = create_app(HabitTracker(FakeStorage(habits)), today_fn=lambda: date(2026, 11, 10))
    app.config["TESTING"] = True
    return app.test_client()

def test_add_habit_appears_on_page():
    client = make_client()
    response = client.post("/habits", data={"name": "Drink water", "category": "Health",
                                            "frequency": "daily"}, follow_redirects=True)
    assert b"Drink water" in response.data


def test_empty_name_shows_error():
    response = make_client().post("/habits", data={"name": "  "}, follow_redirects=True)
    assert b"cannot be empty" in response.data


def test_done_button_marks_habit_and_blocks_duplicate():
    client = make_client()
    client.post("/habits", data={"name": "Read", "category": "L", "frequency": "daily"})
    first = client.post("/habits/1/done", follow_redirects=True)
    assert b"marked done" in first.data
    second = client.post("/habits/1/done", follow_redirects=True)
    assert b"already done" in second.data

def test_delete_route_removes_habit():
    client = make_client()
    client.post("/habits", data={"name": "Read", "category": "L", "frequency": "daily"})
    response = client.post("/habits/1/delete", follow_redirects=True)
    assert b"Deleted" in response.data and b"No habits yet" in response.data

def make_client_with(habits):
    app = create_app(HabitTracker(FakeStorage(habits)), today_fn=lambda: date(2026, 11, 10))
    app.config["TESTING"] = True
    return app.test_client()


def test_category_filter_hides_other_habits():
    client = make_client_with([
        Habit(1, "Alpha", "Health", "daily"),
        Habit(2, "Bravo", "Learning", "daily"),
    ])
    page = client.get("/?category=Learning").data
    assert b"Bravo" in page and b"Alpha" not in page


def test_sort_by_streak_puts_highest_first():
    client = make_client_with([
        Habit(1, "Alpha", "Health", "daily", []),
        Habit(2, "Bravo", "Health", "daily", [date(2026, 11, 10)]),
    ])
    page = client.get("/?sort=streak").data
    assert page.index(b"Bravo") < page.index(b"Alpha")


def test_no_match_message():
    client = make_client_with([Habit(1, "Alpha", "Health", "daily")])
    assert b"No habits match." in client.get("/?category=Finance").data
def test_report_shows_percentage():
    client = make_client_with([
        Habit(1, "Alpha", "Health", "daily", [date(2026, 11, 9), date(2026, 11, 10)],
              date(2026, 11, 9)),
    ])
    page = client.get("/report").data
    assert b"Alpha" in page and b"100%" in page


def test_report_shows_na_for_new_habit():
    client = make_client_with([Habit(1, "Alpha", "Health", "daily", [], date(2026, 11, 10))])
    assert b"n/a" in client.get("/report").data


def test_dashboard_links_to_report():
    assert b"/report" in make_client_with([]).get("/").data
