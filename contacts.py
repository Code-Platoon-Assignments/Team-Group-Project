from rich.console import Console
from rich.markup import escape
from rich.table import Table

from storage import load_csv, save_csv

console = Console()

FILENAME = "contacts.csv"
FIELDNAMES = ["name", "phone", "email"]


# ---------------- The Contact class ----------------


class Contact:
    def __init__(self, name, phone_number, email=""):
        self.name = name
        self.phone_number = phone_number
        self.email = email

    def __str__(self):
        return f"{self.name} - {self.phone_number} - {self.email}"

    def __repr__(self):
        return f"Contact({self.name!r}, {self.phone_number!r}, {self.email!r})"

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, val):
        if not isinstance(val, str) or not val.strip():
            raise ValueError("Name cannot be blank")
        self._name = val.strip().title()

    @property
    def phone_number(self):
        return self._phone_number

    @phone_number.setter
    def phone_number(self, val):
        if not isinstance(val, str):
            raise ValueError("Phone number must be text")
        val = val.strip()

        # A + is only allowed at the very start, so set it aside first.
        digit_count = 0
        for character in val.removeprefix("+"):
            if character in "0123456789":
                digit_count += 1
            elif character not in " -.()":
                raise ValueError(f"Phone number cannot contain '{character}'")

        if digit_count < 7 or digit_count > 15:
            raise ValueError("Phone number must have 7 to 15 digits")
        self._phone_number = val

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, val):
        if not isinstance(val, str):
            raise ValueError("Email must be text")
        val = val.strip()

        # Email is optional, so only check it if something was typed.
        if val:
            username, _, domain = val.partition("@")
            if not username or "." not in domain or "@" in domain or " " in val:
                raise ValueError("Email must look like name@example.com")
        self._email = val

    def to_row(self):
        """Turn this contact into a dictionary that save_csv can write."""
        return {
            "name": self.name,
            "phone": self.phone_number,
            "email": self.email,
        }

    @classmethod
    def from_row(cls, row):
        """Build a contact from a dictionary that load_csv returned."""
        return cls(row.get("name"), row.get("phone"), row.get("email") or "")


# ---------------- Loading and saving ----------------


def load_contacts():
    return [Contact.from_row(row) for row in load_csv(FILENAME)]


def save_contacts(contacts):
    rows = [contact.to_row() for contact in contacts]
    save_csv(FILENAME, rows, FIELDNAMES)


# ---------------- Create, update, delete ----------------


def create_contact(contacts, name, phone_number, email=""):
    contact = Contact(name, phone_number, email)
    contacts.append(contact)
    save_contacts(contacts)
    return contact


def update_contact(contacts, index, name, phone_number, email):
    # Build the new contact first. If anything is invalid, this line raises
    # an error and the old contact is left alone.
    updated = Contact(name, phone_number, email)
    contacts[index] = updated
    save_contacts(contacts)
    return updated


def delete_contact(contacts, index):
    deleted = contacts.pop(index)
    save_contacts(contacts)
    return deleted


# ---------------- Screens ----------------


def show_contacts(contacts):
    if not contacts:
        console.print("[yellow]No contacts yet.[/yellow]")
        return

    table = Table(title="Contacts", title_style="sky_blue2")
    table.add_column("#")
    table.add_column("Name")
    table.add_column("Phone")
    table.add_column("Email")
    for number, contact in enumerate(contacts, start=1):
        # escape() stops Rich from reading [brackets] in the text as styling.
        table.add_row(
            str(number),
            escape(contact.name),
            escape(contact.phone_number),
            escape(contact.email),
        )
    console.print(table)


def choose_contact(contacts):
    """Ask for a row number and return its position in the list."""
    show_contacts(contacts)
    answer = console.input("Contact number: ").strip()
    try:
        number = int(answer)
    except ValueError:
        raise ValueError("Please enter a number from the list") from None
    if number < 1 or number > len(contacts):
        raise ValueError("Please enter a number from the list")
    return number - 1  # People count from 1, but lists count from 0.


def add_screen(contacts):
    name = console.input("Name: ")
    phone_number = console.input("Phone: ")
    email = console.input("Email (press Enter to skip): ")
    contact = create_contact(contacts, name, phone_number, email)
    console.print(f"[green]Added {escape(contact.name)}.[/green]")


def edit_screen(contacts):
    if not contacts:
        show_contacts(contacts)
        return
    index = choose_contact(contacts)
    current = contacts[index]

    console.print("Press Enter to keep the current value.")
    name = console.input(f"Name ({escape(current.name)}): ").strip()
    phone_number = console.input(f"Phone ({escape(current.phone_number)}): ").strip()
    email = console.input(
        f"Email ({escape(current.email or 'none')}), or - to clear: "
    ).strip()
    if email == "-":
        email = ""
    elif not email:
        email = current.email

    updated = update_contact(
        contacts,
        index,
        name or current.name,
        phone_number or current.phone_number,
        email,
    )
    console.print(f"[green]Updated {escape(updated.name)}.[/green]")


def delete_screen(contacts):
    if not contacts:
        show_contacts(contacts)
        return
    index = choose_contact(contacts)
    name = escape(contacts[index].name)
    answer = console.input(f"Delete {name}? (y/n): ").strip().lower()
    if answer in ("y", "yes"):
        delete_contact(contacts, index)
        console.print(f"[green]Deleted {name}.[/green]")
    else:
        console.print("Nothing was deleted.")


# ---------------- Menu ----------------


def run():
    try:
        contacts = load_contacts()
    except ValueError as error:
        console.print(
            f"[red]Could not read data/{FILENAME}: {escape(str(error))}[/red]"
        )
        return

    while True:
        console.print("\n[sky_blue2]Contacts[/sky_blue2]")
        console.print("1. View\n2. Add\n3. Edit\n4. Delete\n5. Back")
        choice = console.input("Choose an option: ").strip()

        try:
            if choice == "1":
                show_contacts(contacts)
            elif choice == "2":
                add_screen(contacts)
            elif choice == "3":
                edit_screen(contacts)
            elif choice == "4":
                delete_screen(contacts)
            elif choice == "5":
                return
            else:
                console.print("[red]Please choose 1 to 5.[/red]")
        except ValueError as error:
            console.print(f"[red]{escape(str(error))}[/red]")


if __name__ == "__main__":
    run()
