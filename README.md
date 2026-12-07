# My Better Self – Habit Tracker

A habit tracker that runs in your web browser. Users create habits, mark them
done each day, and see their streaks and completion percentages. When life gets
in the way (a vacation, a conference, a rest weekend), users log an excused
period so missed days freeze a streak instead of resetting it.

**Author:** Geysa Tumea
**Course:** CS 319 – Fundamentals of Software Engineering, Northeastern Illinois University
**Repository:** https://github.com/geysyz/My-Better-Self-Habit-Tracker.git
**Current version:** Sprint 3 (final)

## Purpose

Busy adults often lose motivation because they cannot see their progress.
My Better Self gives visual proof of progress for habits such as drinking
water, reading, exercising, or taking supplements. It tracks consecutive-day
streaks, shows 30-day completion percentages, and lets users excuse planned or
unavoidable breaks without losing their streak.

## Features

| Story | Feature |
|---|---|
| US-01 | Create a habit with a name, category, and frequency (daily or weekly). Empty names are rejected. |
| US-02 | Mark a habit done for today. A habit cannot be marked done twice in one day. |
| US-03 | View each daily habit's current streak. |
| US-04 | Use the app in a web browser: dashboard with add form, habit list, and Done buttons. |
| US-05 | Delete a habit, with a confirmation prompt. |
| US-06 | Log excused periods (reason, start date, end date) with validation rules. |
| US-07 | Excused days freeze streaks: they neither add to a streak nor break it. |
| US-08 | Filter habits by category and frequency, and sort by streak. |
| US-09 | Progress report with a 30-day completion percentage and bar for each habit. |

### Excused-period rules

| Rule | Behavior |
|---|---|
| Dates | End date cannot be before the start date |
| Future limit | Start date can be at most 30 days ahead |
| Past limit | Start date can be at most 3 days back |
| Length limit | At most 14 days per period |
| Overlap | Excused periods cannot overlap |
| Reason | Reason cannot be empty |
| Streak | Excused days do not add to a streak and do not break it |
| Completion on an excused day | Still counts as a completion |
| Warning | A warning appears if more than 14 excused days were logged in the last 30 days |
| Report | Excused days are excluded from completion percentages |

## Technologies

- Python 3.10 or newer
- Flask (web framework)
- pytest (automated tests)
- Data stored in a local JSON file
- Developed in Visual Studio Code on macOS

## Prerequisites

- Python 3.10 or newer (check with `python3 --version`)
- pip, which is included with Python (check with `python3 -m pip --version`)
- Git, to clone the repository
- A web browser (Chrome, Firefox, Safari, or Edge)

## Installation

Run these commands in a terminal.

1. Clone the repository and enter the project folder:
   ```bash
   git clone https://github.com/geysyz/My-Better-Self-Habit-Tracker.git
   cd My-Better-Self-Habit-Tracker
   ```
2. Create and activate a virtual environment:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```
   (On Windows: `.venv\Scripts\activate`.) Your prompt should now start with `(.venv)`.
3. Install the dependencies (Flask and pytest):
   ```bash
   pip install -r requirements.txt
   ```

## Configuration

No configuration is required.

Optional environment variables:

- `HABIT_TODAY=YYYY-MM-DD` pretends today is a different date. It is used to
  test streaks, excused-period rules, and reports without waiting for real
  days to pass.
- `SECRET_KEY` sets the key Flask uses for status messages. A development
  default is used if it is not set.

## Running the application

With the virtual environment active, run this from the project root (the
folder containing `app.py`):

```bash
python3 app.py
```

Open **http://127.0.0.1:5000** in your browser. Press Ctrl+C in the terminal
to stop the server.

Habits and excused periods are saved to `data/habits.json`, which is created
automatically and is not committed to Git.

## Running the automated tests

From the project root, with the virtual environment active:

```bash
python3 -m pytest
```

Expected result: all 36 tests pass. Use `python3 -m pytest` rather than bare
`pytest` so the imports resolve.

## Trying the application

### Quick tour with sample data

The sample file contains four fictional habits and one vacation (Nov 10–12,
2026). Load it and start the app with a fixed date:

```bash
cp data/sample_habits.json data/habits.json
HABIT_TODAY=2026-11-13 python3 app.py
```

Open http://127.0.0.1:5000. The page should show "Today: 2026-11-13".

| Habit | Streak | Completion (report) |
|---|---|---|
| Drink water | 6 | 100% |
| Exercise | 2 | 100% |
| Read a book | 0 | 33% |
| Take supplements | 0 | 0% |

Drink water was done Nov 5–9 and Nov 13. The Nov 10–12 vacation does not
break the streak, so it is 6. Exercise was not done today, but its streak is
still alive because today is not over and the vacation days are excused.

The steps below use a clean state and the fixed date 2026-11-10, so rejected
and accepted dates behave the same for everyone:

```bash
rm -f data/habits.json
HABIT_TODAY=2026-11-10 python3 app.py
```

### US-01, US-02, US-03, US-04: Add habits, mark done, see streaks

1. In "Add a habit", enter name `Drink water`, category `Health`, frequency
   `daily`, and click **Add**. The message "Added 'Drink water'." appears and
   the habit shows "Streak: 0 day(s)".
2. Click **Add** with the name empty or only spaces. The message "Habit name
   cannot be empty." appears and no habit is added.
3. Click **Done** on Drink water. It shows "Done today" and its streak is 1.
4. Stop the server (Ctrl+C), start it again with the same command, and reload.
   The habit is still there and still done today.

### US-05: Delete a habit

1. Add a habit named `Temporary`.
2. Click **Delete** next to it. A confirmation prompt appears.
3. Cancel the prompt. The habit stays.
4. Click **Delete** again and confirm. The habit disappears with the message
   "Deleted 'Temporary'."
5. Restart the server and reload. The habit is still gone.

### US-06: Log an excused period

1. In "Excused periods", enter reason `Vacation`, start `2026-11-11`, end
   `2026-11-13`, and click **Add**. "Excused period added." appears and the
   period is listed.
2. Try start `2026-11-12`, end `2026-11-10`. Expected: "End date cannot be
   before start date."
3. Try start `2026-12-20`. Expected: a message that the start date is too far
   in the future.
4. Try start `2026-11-06`. Expected: a message that the start date is too far
   in the past.
5. Try start `2026-11-10`, end `2026-11-25`. Expected: "An excused period can
   be at most 14 days."
6. Try start `2026-11-13`, end `2026-11-15`. Expected: an overlap message.
7. Try an empty reason. Expected: "Reason cannot be empty."
8. Restart the server and reload. The Vacation period is still listed.
9. Click **Remove** next to it. The period disappears.

Rejected entries are never added to the list.

### US-07: Excused days freeze a streak

1. Load the sample data as described in "Quick tour" (date 2026-11-13).
2. Drink water shows a streak of **6**: five days (Nov 5–9), the three
   vacation days skipped, and Nov 13.
3. Exercise shows a streak of **2** even though it was not done today.
4. Read a book shows **0**: its gap on Nov 6–9 is not excused, so the streak
   broke.
5. To see the difference, click **Remove** next to the Vacation period. Drink
   water drops to a streak of **1**. Re-load the sample file to restore it.

### US-08: Filter and sort

1. Load the sample data (date 2026-11-13).
2. Choose **Learning** in Category and click **Apply**. Only Read a book is
   listed.
3. Choose **Health** and **Streak (high to low)**, then **Apply**. Drink water
   (6) is listed first, then Exercise (2), then Take supplements (0).
4. Open `http://127.0.0.1:5000/?category=Finance`. "No habits match." appears.
5. Click **Reset**. All habits return.

### US-09: Progress report

1. With the sample data loaded (date 2026-11-13), click **View progress
   report**.
2. Expected: Drink water 100%, Exercise 100%, Read a book 33%, Take
   supplements 0%, each with a progress bar. The Nov 10–12 vacation is not
   counted against any habit.
3. Return to the dashboard, add a new habit, and open the report again. The
   new habit shows "n/a" because it has no days to measure yet.

## Console interface (Sprint 1, legacy)

The original console menu still runs with `python3 main.py` from the project
root. It supports adding habits, marking them done, and viewing streaks. It
does **not** support deleting, excused periods, filtering, sorting, or
reports. Use the web app for the full application.

## Project structure

```
app.py                 Flask web app (routes)
main.py                Console menu (Sprint 1, legacy)
requirements.txt       Dependencies (flask, pytest)
templates/
  index.html           Dashboard
  report.html          Progress report
habit_tracker/
  habit.py             Habit class: completions, streak, completion rate
  excuse.py            ExcusedPeriod and ExcusePolicy (excused-period rules)
  storage.py           HabitStorage interface (abstraction)
  repository.py        JSON file storage
  tracker.py           Application logic (add, delete, filter, sort, streaks)
tests/                 Automated tests (pytest)
data/
  sample_habits.json   Fictional sample data
```

## Design notes

- **Dependency Inversion:** `HabitTracker` depends on the `HabitStorage`
  abstraction, and `create_app` receives its tracker and clock. Tests use an
  in-memory `FakeStorage` and a fixed date.
- **Single Responsibility:** `ExcusePolicy` only decides which excused periods
  are valid and which days are excused. `Habit` calculates streaks and
  completion rates. `HabitTracker` coordinates, and `HabitRepository` only
  reads and writes the file.

## Known limitations

- Habits cannot be edited (only added or deleted). Deleting a habit removes
  its history permanently.
- Excused periods apply to all habits, not to individual ones.
- Streaks and completion percentages are calculated for daily habits only;
  weekly habits show "n/a".
- Completion percentages cover the last 30 days only.
- No reminders, login, or accounts; data is stored in a single local file.
- The console interface does not support features added after Sprint 1.
- The development server (`python3 app.py`) is intended for local use, not
  deployment.

## Possible future work

Edit habits, weekly streaks, per-habit excused periods, reminders, and a
deployed version with user accounts.