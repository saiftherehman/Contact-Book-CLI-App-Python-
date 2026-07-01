def add_contact(contacts):
    name = input("Enter contact name: ").strip()
    phone = input("Enter the phone number: ").strip()
    email = input("Enter the Email (optional): ").strip()

    contacts[name] = {
        "phone": phone,
        "email": email
    }

    print(f"Contact '{name}' added successfully!")


def view_contact(contacts):
    if not contacts:
        print("No contacts found.")
        return

    print("\n==== All Contacts ====")
    for name, info in contacts.items():
        print(f"Name: {name}")
        print(f"Phone: {info['phone']}")
        print(f"Email: {info['email']}")
        print("------------------------")


def search_contact(contacts):
    name = input("Enter the name: ").strip()

    if name in contacts:
        print("\nContact found:")
        print(f"Name: {name}")
        print(f"Phone: {contacts[name]['phone']}")
        print(f"Email: {contacts[name]['email']}")
    else:
        print(f"No contact found with the name: {name}")


def main():
    contacts = {}

    while True:
        print("\nWelcome to the Contact Book CLI App!")
        print("=== Select an option ===")
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Search Contact")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            add_contact(contacts)

        elif choice == "2":
            view_contact(contacts)

        elif choice == "3":
            search_contact(contacts)

        elif choice == "4":
            print("Goodbye!")
            break

        else:
            print("Invalid Selection. Try again.")


main()
