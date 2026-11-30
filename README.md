# Appointment Scheduler

A small command-line program in Python for booking appointments in a 5-day week (Monday to Friday). Each day has 8 time slots. You can book, cancel and move appointments, see the free slots in a day, and save or load the schedule to a JSON file.

## Files

| File | What it holds |
|------|---------------|
| `models.py` | The classes `Client`, `Appointment`, `Day` and `Scheduler` |
| `main.py` | The text menu the user interacts with |
| `appointments.json` | The saved appointments (used by Save and Load) |
| `README.md` | This file: what the program does and how to use it |
| `.gitignore` | Tells Git to skip the `__pycache__/` folder |

## How to run

You need Python 3. In the project folder, run:

```
python main.py
```

## Menu options

| Option | What it does |
|--------|--------------|
| 1. Book | Asks for an ID, client name, day and slot (1-8), then books it if the slot is free |
| 2. Cancel | Asks for an ID and removes that appointment |
| 3. Move | Asks for an ID, a new day and a new slot, then moves the appointment if the new slot is free |
| 4. Show day | Asks for a day and shows its free slots and the longest run of free slots in a row |
| 5. Save | Saves all appointments to `appointments.json` |
| 6. Load | Loads appointments from `appointments.json`, or prints "File not found." |
| 7. Exit | Closes the program |

## How to test

1. Run `python main.py`.
2. Choose 1 and book ID `A1`, name `Sara`, day `Monday`, slot `3`. It should print `Booked.`
3. Choose 4 and type `Monday`. You should see free slots `[1, 2, 4, 5, 6, 7, 8]` and a longest free run of `5`.
4. Choose 4 and type `Sunday`. It should print `Unknown day.`
5. Choose 1 again with slot `9`. It should print `Invalid slot.`

## Who did what

| Member | Work |
|--------|------|
| Adam | Repo setup, issues, project board, merges including the merge conflict fix, menu, classes |
| Lamita | Classes, Scheduler, testing, bug fixes |
| Celine | README, testing, pseudocode, flowchart, classes |
| Charbel | Testing, classes, pseudocode, flowcharts, bug fixes |
