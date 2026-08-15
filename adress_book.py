from collections import UserDict


class Field:
    def __init__(self, value):
        self.value = value


    def __str__(self):
        return str(self.value)


class Name(Field):
    """Necessary field for the contact's name."""
    pass

class Phone(Field):
    """Field for the contact's phone number with 10characters validation."""

    def __init__(self, value):
        if not self._is_valid_phone(value):
            raise ValueError("Phone number must contain exactly 10 digits.")
        super().__init__(value)

    @staticmethod
    def _is_valid_phone(phone_number: str) -> bool:
        return isinstance(phone_number, str) and len(phone_number) == 10 and phone_number.isdigit()


class Record: 
    """Class for storing contact information (name and list of phone numbers)"""

    def __init__(self, name: str):
        self.name = Name(name)
        self.phones = []

    def add_phone(self, phone_number: str) -> None:
        """Adds a phone number to the list"""

        self.phones.append(Phone(phone_number))


    def remove_phone(self, phone_number: str) -> None:
        """Removes phone number from the list"""

        phone_object = self.find_phone(phone_number)
        if phone_object:
            self.phones.remove(phone_object)
        else:
            raise ValueError(f"Phone {phone_number} not found.")

    def edit_phone(self, old_phone_number: str, new_phone_number: str) -> None:
        """Edits existing phone number in the list"""

        phone = self.find_phone(old_phone_number)

        if phone is None:
            raise ValueError(f"Phone {old_phone_number} not found.")

        index = self.phones.index(phone)
        self.phones[index] = Phone(new_phone_number)



    def find_phone(self, phone_number: str) -> Phone | None:
        """Finds a phone number in the list and returns the PHone object"""

        for phone in self.phones:
            if phone.value == phone_number:
                return phone

        return None

    def __str__(self) -> str:
        return f"Contact name: {self.name.value}, phones: {'; '.join(p.value for p in self.phones)}"


class AddressBook(UserDict):
    """Class for managing a collection of contact records."""

    def add_record(self, record: Record) -> None:
        """Adds a new record to the address book"""

        self.data[record.name.value] = record

    def find(self, name: str) -> Record | None:
        """Finds a record by name and returns the Record object"""

        return self.data.get(name)

    def delete(self, name: str) -> None:
        """Deletes a record by name"""

        if name in self.data:
            del self.data[name]
        else:
            raise ValueError(f"Record with name {name} not found.")


if __name__ == "__main__":

    # Створення нової адресної книги
    book = AddressBook()

    # Створення запису для John
    john_record = Record("John")
    john_record.add_phone("1234567890")
    john_record.add_phone("5555555555")

    # Додавання запису John до адресної книги
    book.add_record(john_record)

    # Створення та додавання нового запису для Jane
    jane_record = Record("Jane")
    jane_record.add_phone("9876543210")
    book.add_record(jane_record)

    # Виведення всіх записів у книзі
    for name, record in book.data.items():
        print(record)

    # Знаходження та редагування телефону для John
    john = book.find("John")
    john.edit_phone("1234567890", "1112223333")

    print(john)  # Виведення: Contact name: John, phones: 1112223333; 5555555555

    # Пошук конкретного телефону в записі John
    found_phone = john.find_phone("5555555555")
    print(f"{john.name}: {found_phone}")  # Виведення: 5555555555

    # Видалення запису Jane
    book.delete("Jane")