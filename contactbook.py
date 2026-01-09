# Simple Contact Book Program

contacts = {}

while True:
    print("\n--- Contact Book ---")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter name: ")
        phone = input("Enter phone number: ")
        contacts[name] = phone
        print("Contact added successfully!")

    elif choice == "2":
        if contacts == {}:
            print("No contacts available.")
        else:
            print("\nContacts:")
            for name in contacts:
                print(name, ":", contacts[name])

    elif choice == "3":
        name = input("Enter name to search: ")
        if name in contacts:
            print("Phone number:", contacts[name])
        else:
            print("Contact not found.")

    elif choice == "4":
        print("Exiting Contact Book. Thank you!")
        break

    else:
        print("Invalid choice. Please try again.")
