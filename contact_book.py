import os
FILE_NAME = "contacts.txt"
def load_contacts():
    contacts = {}
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            for line in file:
                if ":" in line:
                    name, phone = line.strip().split(":")
                    contacts[name] = phone
    return contacts
def save_contacts(contacts):
    with open(FILE_NAME, "w") as file:
        for name, phone in contacts.items():
            file.write(f"{name}:{phone}\n")
def add_contact(contacts):
    name = input("Enter name: ")
    phone = input("Enter phone number: ")
    contacts[name] = phone
    save_contacts(contacts)
    print(f"\nContact '{name}' added\n")
def view_contacts(contacts):
    if not contacts:
        print("\nNo contacts found.\n")
    else:
        print("\nAll Contacts")
        for name, phone in contacts.items():
            print(f"Name: {name}, Phone: {phone}")
        print()
def search_contact(contacts):
    name = input("Enter name to search: ")
    if name in contacts:
        print(f"\nFound: {name} → {contacts[name]}\n")
    else:
        print(f"\nContact '{name}' not found!\n")
def delete_contact(contacts):
    name = input("Enter name to delete: ")
    if name in contacts:
        del contacts[name]
        save_contacts(contacts)
        print(f"\nContact '{name}' deleted!\n")
    else:
        print(f"\nContact '{name}' not found!\n")

contacts = load_contacts()

while True:
    print("1. Add Contact")
    print("2. View All Contacts")
    print("3. Search Contact by Name")
    print("4. Delete Contact")
    print("5. Exit")

    choice = input("Enter your choice 1 to 5:")

    if choice == "1":
        add_contact(contacts)

    elif choice == "2":
        view_contacts(contacts)

    elif choice == "3":
        search_contact(contacts)

    elif choice == "4":
        delete_contact(contacts)

    elif choice == "5":
        print("\nExit")
        break

    else:
        print("\nInvalid\n")
