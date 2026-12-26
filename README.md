#  Contact Book CLI App (Python)

A simple and beginner‑friendly **Command Line Interface (CLI)** application written in Python that allows users to **add**, **view**, and **search** contacts.  
This project is perfect for learning basic Python concepts such as dictionaries, functions, loops, and user input handling.

---

##  Features

- **Add Contact**  
  Store a contact with name, phone number, and optional email.

- **View Contacts**  
  Display all saved contacts in a clean formatted list.

- **Search Contact**  
  Look up a contact by name and view their details.

- **Exit Program**  
  Safely close the application.

---

##  How It Works

The app stores contacts in a Python dictionary:

```python
contacts = {
    "John": {"phone": "12345", "email": "john@example.com"},
    "Sara": {"phone": "98765", "email": ""}
}
```

Each menu option calls a dedicated function:

- `add_contact()` → Adds a new contact  
- `view_contact()` → Prints all contacts  
- `search_contact()` → Finds a contact by name  
- `main()` → Runs the menu loop  

---

##  Project Structure

```
contact-book/
│
├── contact_book.py   # Main CLI script
└── README.md         # Project documentation
```

---

##  Code Review Summary

Your code is **clean, functional, and bug‑free**.  
All functions behave correctly, input handling is safe, and the loop logic is solid.

Minor optional improvements (not required):

- Add validation for empty names or phone numbers  
- Save contacts to a file (JSON) for persistence  
- Add delete or update functionality  

If you want, I can implement any of these enhancements.

---

##  Running the App

Make sure you have Python installed, then run:

```bash
python contact_book.py
```

You’ll see:

```
Welcome to the Contact Book CLI App!
=== Select an option ===
1. Add Contact
2. View Contacts
3. Search Contact
4. Exit
```

---

##  Example Usage

### Adding a Contact
```
Enter contact name: Alex
Enter the phone number: 555-1234
Enter the Email (optional): alex@mail.com
Contact 'Alex' added successfully!
```

### Viewing Contacts
```
==== All Contacts ====
Name: Alex
Phone: 555-1234
Email: alex@mail.com
------------------------
```

### Searching
```
Enter the name: Alex
Contact found:
Name: Alex
Phone: 555-1234
Email: alex@mail.com
```

---

##  Future Enhancements

- File storage (JSON/CSV)  
- Update & delete contact options  
- Input validation  
- GUI version using Tkinter  

## Licence

MIT, see `LICENSE`. Copyright (c) 2026 saiftherehman.
