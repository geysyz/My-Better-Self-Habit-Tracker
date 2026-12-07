import os
from datetime import date

from flask import Flask, flash, redirect, render_template, request, url_for

from habit_tracker.repository import HabitRepository
from habit_tracker.tracker import HabitTracker, get_today

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, "data", "habits.json")


def create_app(tracker=None, today_fn=get_today):
    """The tracker and the clock are injected so tests can fake both."""
    app = Flask(__name__)
    app.secret_key = os.environ.get("SECRET_KEY", "dev-only-change-me")
    tracker = tracker or HabitTracker(HabitRepository(DATA_FILE))

    @app.get("/")
    def index():
        today = today_fn()
        category = request.args.get("category", "all")
        frequency = request.args.get("frequency", "all")
        sort = request.args.get("sort", "")
        habits = tracker.filter_and_sort(today, category, frequency, sort)
        rows = []
        for h in habits:
            streak = tracker.streak_for(h, today) if h.frequency == "daily" else None
            rows.append({"habit": h, "streak": streak, "done": h.is_done_on(today)})
        return render_template(
            "index.html", rows=rows, today=today, periods=tracker.list_periods(),
            categories=tracker.categories(), selected_category=category,
            selected_frequency=frequency, selected_sort=sort,
            filtered=(category != "all" or frequency != "all"),
        )

    @app.post("/habits")
    def add_habit():
        habit, error = tracker.add_habit(
            request.form.get("name", ""),
            request.form.get("category", ""),
            request.form.get("frequency", "daily"),
            today_fn(),
        )
        flash(error or f"Added '{habit.name}'.", "error" if error else "ok")
        return redirect(url_for("index"))

    @app.post("/habits/<int:habit_id>/done")
    def mark_done(habit_id):
        ok, message = tracker.mark_done(habit_id, today_fn())
        flash(message, "ok" if ok else "error")
        return redirect(url_for("index"))

    def parse_date(text):
        try:
            return date.fromisoformat(text)
        except ValueError:
            return None

    @app.post("/excused")
    def add_excused():
        today = today_fn()
        period, error = tracker.add_excused_period(
            parse_date(request.form.get("start", "")),
            parse_date(request.form.get("end", "")),
            request.form.get("reason", ""), today)
        flash(error or "Excused period added.", "error" if error else "ok")
        if period and tracker.excuse_warning(today):
            flash(tracker.excuse_warning(today), "error")
        return redirect(url_for("index"))

    @app.post("/excused/<int:period_id>/delete")
    def delete_excused(period_id):
        ok, message = tracker.delete_excused_period(period_id)
        flash(message, "ok" if ok else "error")
        return redirect(url_for("index"))

    @app.post("/habits/<int:habit_id>/delete")
    def delete_habit(habit_id):
        ok, message = tracker.delete_habit(habit_id)
        flash(message, "ok" if ok else "error")
        return redirect(url_for("index"))

    @app.get("/report")
    def report():
        today = today_fn()
        rows = [{"habit": h, "rate": tracker.completion_rate_for(h, today)}
                for h in tracker.list_habits()]
        return render_template("report.html", rows=rows, today=today)

    return app




if __name__ == "__main__":
    create_app().run(debug=True)