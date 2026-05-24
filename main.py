import json
import datetime

class SlamBook:
    def __init__(self):
        self.entries = []
        self.questions = [
            "What is your name?",
            "What is your favorite color?",
            "What is your favorite food?",
            "What is your hobby?",
            "What is your dream job?",
            "What is your favorite movie?",
            "What is your favorite song?",
            "What is your best memory?",
            "What is one word your friends use to describe you?",
            "What is your biggest goal in life?"
        ]

    def add_entry(self):
        print("\n--- New Slam Book Entry ---")
        entry = {}
        for q in self.questions:
            answer = input(q + " ")
            entry[q] = answer
        entry["timestamp"] = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.entries.append(entry)
        print("\nEntry saved!\n")

    def view_entries(self):
        if not self.entries:
            print("No entries yet.")
            return
        print("\n--- Slam Book Entries ---")
        for i, entry in enumerate(self.entries, 1):
            print(f"\nEntry {i}:")
            for q, a in entry.items():
                print(f"{q}: {a}")

    def save_to_file(self, filename="slambook.json"):
        with open(filename, "w") as f:
            json.dump(self.entries, f, indent=4)
        print(f"\nAll entries saved to {filename}!")

    def load_from_file(self, filename="slambook.json"):
        try:
            with open(filename, "r") as f:
                self.entries = json.load(f)
            print(f"\nLoaded {len(self.entries)} entries from {filename}.")
        except FileNotFoundError:
            print("No saved file found. Starting fresh.")

def main():
    book = SlamBook()
    book.load_from_file()

    while True:
        print("\n--- Slam Book Menu ---")
        print("1. Add new entry")
        print("2. View all entries")
        print("3. Save entries")
        print("4. Exit")
        choice = input("Choose an option: ")

        if choice == "1":
            book.add_entry()
        elif choice == "2":
            book.view_entries()
        elif choice == "3":
            book.save_to_file()
        elif choice == "4":
            print("Goodbye! Your slam book adventure ends here.")
            break
        else:
            print("Invalid choice, try again.")

if __name__ == "__main__":
    main()
