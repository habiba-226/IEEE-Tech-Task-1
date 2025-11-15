import json
import os
import csv

DATA_FILE = "ieee_members.json"

# Load members from JSON
def load_members():
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r") as f:
                return json.load(f)
        except json.JSONDecodeError:
            print("Warning: file empty, starting fresh.")
            return {}
    return {}

# Save members to JSON
def save_members(members):
    with open(DATA_FILE, "w") as f:
        json.dump(members, f, indent=4)
    print("\nData saved successfully\n")

# Add member
def add_member(members):
    print("\nAdd New Member")
    name = input("Enter member name: ").strip()
    uni_id = input("Enter university ID: ").strip()
    department = input("Enter department: ").strip()

    if not name or not uni_id or not department:
        print("Error: All fields are required\n")
        return

    if uni_id in members:
        print("Error: This ID already exists\n")
        return

    members[uni_id] = {"name": name, "department": department}
    print(f"Member '{name}' added successfully\n")
    save_members(members)

# View members 
def view_members(members):
    if not members:
        print("No members found.\n")
        return
    print("\nMember List")
    for uid, info in members.items():
        print(f"ID: {uid} | Name: {info['name']} | Department: {info['department']}")
    print()

# Search member 
def search_member(members):
    key = input("Search by Name or ID: ").strip().lower()
    for uid, info in members.items():
        if key == uid.lower() or key == info["name"].lower():
            print(f"\nMember Found:\nName: {info['name']}\nID: {uid}\nDepartment: {info['department']}\n")
            return
    print("Member not found.\n")

# Update member 
def update_member(members):
    member_id = input("Enter ID to update: ").strip()
    if member_id not in members:
        print("ID not found.\n")
        return
    print("Leave blank to keep old value.")
    new_name = input("New name: ").strip()
    new_dep = input("New department: ").strip()
    if new_name:
        members[member_id]["name"] = new_name
    if new_dep:
        members[member_id]["department"] = new_dep
    print("Member updated!\n")
    save_members(members)

# Delete member
def delete_member(members):
    member_id = input("Enter ID to delete: ").strip()
    if member_id in members:
        del members[member_id]
        print("Member deleted!\n")
        save_members(members)
    else:
        print("ID not found.\n")

# Sort members
def sort_members(members):
    print("\n1. Sort by Name\n2. Sort by ID")
    choice = input("Choose option: ")
    if choice == "1":
        sorted_list = sorted(members.items(), key=lambda x: x[1]["name"].lower())
    elif choice == "2":
        sorted_list = sorted(members.items(), key=lambda x: x[0])
    else:
        print("Invalid choice\n")
        return
    print("\nSorted Members")
    for uid, info in sorted_list:
        print(f"ID: {uid} | Name: {info['name']} | Department: {info['department']}")
    print()

# Export to CSV 
def export_to_csv(members, filename="ieee_members.csv"):
    if not members:
        print("No members to export.\n")
        return
    with open(filename, "w", newline="", encoding="utf-8") as csv_file:
        writer = csv.writer(csv_file)
        writer.writerow(["ID", "Name", "Department"])
        for uid, info in members.items():
            writer.writerow([uid, info["name"], info["department"]])
    print(f"\nCSV file exported successfully as '{filename}'\n")

def main():
    members = load_members()
    while True:
        print("\nIEEE Member Management System")
        print("1. Add Member")
        print("2. View Members")
        print("3. Search Member")
        print("4. Delete Member")
        print("5. Update Member")
        print("6. Sort Members")
        print("7. Save Data")
        print("8. Exit")
        print("9. Export to CSV")
        choice = input("Enter choice: ")

        if choice == "1":
            add_member(members)
        elif choice == "2":
            view_members(members)
        elif choice == "3":
            search_member(members)
        elif choice == "4":
            delete_member(members)
        elif choice == "5":
            update_member(members)
        elif choice == "6":
            sort_members(members)
        elif choice == "7":
            save_members(members)
        elif choice == "8":
            save_members(members)
            print("Exiting system.")
            break
        elif choice == "9":
            export_to_csv(members)
        else:
            print("Invalid choice.\n")

if __name__ == "__main__":
    main()
