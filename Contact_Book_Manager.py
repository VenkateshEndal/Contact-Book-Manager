# -------------------------------
# Simple Contact Book in Python
# -------------------------------

# Store contacts as a list of dictionaries
contacts = []

# -------------------------------
# Function: Add a contact
# -------------------------------
def add_contact(name, phone, email):
    """Add a new contact to the contact list."""
    contact = {"name": name.lower(), "phone": phone, "email": email}
    contacts.append(contact)
    print(f"✅ Contact '{name}' added.")

# -------------------------------
# Function: View all contacts
# -------------------------------
def view_contacts():
    """Display all saved contacts."""
    if not contacts:  # If list is empty
        print("📭 No contacts available.")
        return
    for i, c in enumerate(contacts, 1):  # Enumerate for numbering
        print(f"{i}. {c['name'].title()} | {c['phone']} | {c['email']}")

# -------------------------------
# Function: Search a contact (Linear Search)
# -------------------------------
def search_contact(name):
    """Search contact by name (case-insensitive)."""
    name = name.lower()
    for c in contacts:
        if c['name'] == name:  # Linear search
            print(f"🔍 Found: {c['name'].title()} | {c['phone']} | {c['email']}")
            return
    print("❌ Contact not found.")

# -------------------------------
# Function: Delete a contact
# -------------------------------
def delete_contact(name):
    """Delete a contact by name."""
    name = name.lower()
    for c in contacts:
        if c['name'] == name:
            contacts.remove(c)  # Remove the contact from list
            print(f"🗑️ Contact '{name}' deleted.")
            return
    print("❌ Contact not found.")

# -------------------------------
# Function: Sort contacts alphabetically
# -------------------------------
def sort_contacts():
    """Sort all contacts alphabetically by name."""
    contacts.sort(key=lambda x: x['name'])
    print("✅ Contacts sorted by name.")

# -------------------------------
# Main Program Loop
# -------------------------------
while True:
    print("\n--- Contact Book ---")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Delete Contact")
    print("5. Sort Contacts")
    print("6. Exit")

    choice = input("Choose an option (1-6): ")

    if choice == '1':
        name = input("Name: ")
        phone = input("Phone: ")
        email = input("Email: ")
        add_contact(name, phone, email)
    elif choice == '2':
        view_contacts()
    elif choice == '3':
        name = input("Enter name to search: ")
        search_contact(name)
    elif choice == '4':
        name = input("Enter name to delete: ")
        delete_contact(name)
    elif choice == '5':
        sort_contacts()
    elif choice == '6':
        print("👋 Exiting Contact Book.")
        break
    else:
        print("❗ Invalid option. Please try again.")
