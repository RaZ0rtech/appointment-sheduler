from models import Scheduler

FILE = "appointments.json"


def ask_slot(prompt):
    text = input(prompt).strip()
    if not text.isdigit():
        return None
    slot = int(text)
    if slot < 1 or slot > 8:
        return None
    return slot


def book_menu(scheduler):
    appt_id = input("Appointment ID: ").strip()
    name = input("Client name: ").strip()
    day = input("Day (Monday-Friday): ").strip().capitalize()
    slot = ask_slot("Slot (1-8): ")
    if slot is None:
        print("Invalid slot.")
        return
    if scheduler.book(appt_id, name, day, slot):
        print("Booked.")
    else:
        print("Could not book.")


def cancel_menu(scheduler):
    appt_id = input("Appointment ID to cancel: ").strip()
    if scheduler.cancel(appt_id):
        print("Cancelled.")
    else:
        print("Appointment not found.")


def move_menu(scheduler):
    appt_id = input("Appointment ID to move: ").strip()
    day = input("New day (Monday-Friday): ").strip().capitalize()
    slot = ask_slot("New slot (1-8): ")
    if slot is None:
        print("Invalid slot.")
        return
    if scheduler.move(appt_id, day, slot):
        print("Moved.")
    else:
        print("Could not move.")


def show_day(scheduler):
    day_name = input("Day (Monday-Friday): ").strip().capitalize()
    if day_name not in scheduler.days:
        print("Unknown day.")
        return
    day = scheduler.days[day_name]
    print("Free slots:", day.free_slots())
    print("Longest free run:", day.longest_free_run())


def save_menu(scheduler):
    scheduler.save(FILE)
    print("Saved to", FILE)


def load_menu(scheduler):
    if scheduler.load(FILE):
        print("Loaded from", FILE)
    else:
        print("File not found.")


def main():
    scheduler = Scheduler()
    while True:
        print()
        print("1. Book")
        print("2. Cancel")
        print("3. Move")
        print("4. Show day")
        print("5. Save")
        print("6. Load")
        print("7. Exit")
        choice = input("Choose: ").strip()
        if choice == "1":
            book_menu(scheduler)
        elif choice == "2":
            cancel_menu(scheduler)
        elif choice == "3":
            move_menu(scheduler)
        elif choice == "4":
            show_day(scheduler)
        elif choice == "5":
            save_menu(scheduler)
        elif choice == "6":
            load_menu(scheduler)
        elif choice == "7":
            print("Goodbye.")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
