import pytest

import contacts
import storage
from contacts import Contact


@pytest.fixture(autouse=True)
def temporary_data_folder(tmp_path, monkeypatch):
    """Save to a temporary folder so tests never touch real contacts."""
    monkeypatch.setattr(storage, "DATA_DIR", tmp_path)


def type_answers(monkeypatch, answers):
    """Pretend the user typed these answers, one per prompt."""
    remaining = iter(answers)
    monkeypatch.setattr(contacts.console, "input", lambda prompt: next(remaining))


# ---------------- Validation ----------------


def test_contact_cleans_up_values():
    contact = Contact("  ava jones ", " 333-0123 ", " ava@example.com ")
    assert contact.name == "Ava Jones"
    assert contact.phone_number == "333-0123"
    assert contact.email == "ava@example.com"


def test_email_is_optional():
    assert Contact("Ava", "333-0123").email == ""


@pytest.mark.parametrize("name", ["", "   ", None])
def test_bad_names(name):
    with pytest.raises(ValueError):
        Contact(name, "333-0123")


@pytest.mark.parametrize("phone", ["0123456", "(555) 123-4567", "+44 20 7946 0958"])
def test_good_phone_numbers(phone):
    assert Contact("Ava", phone).phone_number == phone


@pytest.mark.parametrize("phone", ["", "123", "555-CALL-NOW", "1" * 16, "555+1234567"])
def test_bad_phone_numbers(phone):
    with pytest.raises(ValueError):
        Contact("Ava", phone)


@pytest.mark.parametrize("email", ["ava", "@example.com", "ava@example", "a@b@c.com"])
def test_bad_emails(email):
    with pytest.raises(ValueError):
        Contact("Ava", "333-0123", email)


# ---------------- Create, read, update, delete ----------------


def test_no_file_means_no_contacts():
    assert contacts.load_contacts() == []


def test_create_and_read():
    contacts.create_contact([], "Ava", "0123456", "ava@example.com")
    saved = contacts.load_contacts()
    assert len(saved) == 1
    assert saved[0].to_row() == {
        "name": "Ava",
        "phone": "0123456",
        "email": "ava@example.com",
    }


def test_update():
    people = []
    contacts.create_contact(people, "Ava", "333-0123")
    contacts.update_contact(people, 0, "Ava Jones", "333-9999", "")
    saved = contacts.load_contacts()
    assert len(saved) == 1
    assert saved[0].name == "Ava Jones"
    assert saved[0].phone_number == "333-9999"


def test_bad_update_changes_nothing():
    people = []
    contacts.create_contact(people, "Ava", "333-0123")
    with pytest.raises(ValueError):
        contacts.update_contact(people, 0, "New Name", "bad phone", "")
    assert people[0].name == "Ava"
    assert contacts.load_contacts()[0].name == "Ava"


def test_delete():
    people = []
    contacts.create_contact(people, "Ava", "333-0123")
    contacts.create_contact(people, "Ben", "333-4567")
    contacts.delete_contact(people, 0)
    assert [person.name for person in contacts.load_contacts()] == ["Ben"]


# ---------------- Menu ----------------


def test_menu_add_edit_delete(monkeypatch):
    type_answers(
        monkeypatch,
        [
            "2", "ava", "333-0123", "ava@example.com",  # add Ava
            "2", "ben", "333-4567", "",  # add Ben with no email
            "3", "1", "", "333-9999", "-",  # edit Ava: keep name, clear email
            "4", "2", "y",  # delete Ben
            "5",  # back
        ],
    )
    contacts.run()
    saved = contacts.load_contacts()
    assert [person.to_row() for person in saved] == [
        {"name": "Ava", "phone": "333-9999", "email": ""}
    ]


def test_menu_survives_bad_input(monkeypatch):
    contacts.create_contact([], "Ava", "333-0123")
    type_answers(
        monkeypatch,
        [
            "9",  # not a menu option
            "2", "Ben", "123", "",  # phone too short
            "3", "0",  # row 0 does not exist
            "4", "abc",  # not a number
            "4", "1", "n",  # change of mind
            "5",
        ],
    )
    contacts.run()
    assert [person.name for person in contacts.load_contacts()] == ["Ava"]


def test_damaged_file_is_left_alone(tmp_path):
    path = tmp_path / "contacts.csv"
    path.write_text("name,phone,email\nAva,oops,\n")
    contacts.run()
    assert path.read_text() == "name,phone,email\nAva,oops,\n"
