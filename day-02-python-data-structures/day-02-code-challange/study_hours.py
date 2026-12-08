import json
from datetime import datetime

LOG_FILE = "study_log.json"

def show_menu():
    print(" \nStudy Hours Logger")
    print("1. Log Study Hours")
    print("2. View all Study Log")
    print("3. Summary by subject")
    print("4. Quit")

def load_logs(path=LOG_FILE):
    #Return the saved list o entries, or an empty list on the first run
    try:
        with open(path) as f:
            return json.load(f)
    except FileNotFoundError:
        return []

#Write the list of entries to a JSOM file
def save_logs(logs, path=LOG_FILE):
    with open(path, "w") as f:
        json.dump(logs, f, indent=4)

#Build one enrty dictionary. Raises ValueError if the input is invalid
def make_entry(subject, hours, day=None):
    if not subject:
        raise ValueError("Subject cannot be empty")
    if hours <= 0:
        raise ValueError("Hours must be greater than zero")
    return{
        "date": day or datetime.now().isoformat(),
        "subject": subject,
        "hours": hours
    }

#Ask the user for a subject and hours, then add the entry to logs
def add_logs(logs):
    subject = input("Subject: ")
    try:
        hours = float(input("Hour studied: "))
    except ValueError:
        print("Please enter a number, like 1.5")
        return False

    try:
        entry = make_entry(subject, hours)
    except ValueError as error:
        print(error)
        return False

    logs.append(entry)

    print(f"Logged {entry['hours']} hours for {entry['subject']}.")
    return True

def view_logs(logs):
    """Print every entry in a neat table."""
    if not logs:
        print("No study sessions logged yet.")
        return
    print(f"\n{'#':<4}{'Date':<13}{'Subject':<16}Hours")
    print("-" * 40)
    for number, entry in enumerate(logs, start=1):
        print(f"{number:<4}{entry['date']:<13}{entry['subject']:<16}{entry['hours']}")


def summary_by_subject(logs):
    """Return a dictionary of subject -> total hours."""
    totals = {}
    for entry in logs:
        subject = entry["subject"]
        totals[subject] = totals.get(subject, 0) + entry["hours"]
    return totals


def print_summary(logs):
    """Print total hours per subject (biggest first) and a grand total."""
    if not logs:
        print("Nothing to summarise yet. Log some study time first!")
        return
    totals = summary_by_subject(logs)
    print("\nHours per subject")
    print("-" * 25)
    for subject, hours in sorted(totals.items(), key=lambda pair: pair[1], reverse=True):
        print(f"{subject:<16}{hours}")
    print("-" * 25)
    print(f"{'TOTAL':<16}{sum(totals.values())}")


def main():
    logs = load_logs()
    while True:
        show_menu()
        choice = input("Choose an option: ").strip()
        if choice == "1":
            if add_logs(logs):
                save_logs(logs)
        elif choice == "2":
            view_logs(logs)
        elif choice == "3":
            print_summary(logs)
        elif choice == "4":
            print("Keep going. See you tomorrow!")
            break
        else:
            print("Please enter 1, 2, 3 or 4.")


if __name__ == "__main__":
    main()
