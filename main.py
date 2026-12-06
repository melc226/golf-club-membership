"""Run the golf club membership menu"""

from pathlib import Path
from members import AmateurMember, ProfessionalMember
from registration_store import RegistrationStore

def read_whole_number(prompt):
    """Keep asking until the user enters a whole number"""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please enter a whole number, such as 15.")

def show_saved_registrations(records_file):
    """List the saved members and their fees"""
    members = RegistrationStore(records_file).load_members()
    if not members:
        print("No registrations saved yet.")
        return

    print("\nSaved registrations:")
    for member in members:
            print(member.fee_summary())

def register_amateur_member(records_file):
    """Ask for an amateur's details, save them, and show the fee"""
    name = input("Enter the memeber's name: ")
    print(" Member name:", name)

    age = read_whole_number("Enter the member's age: ")
    print("Member age:", age)

    gender = input("Enter the member's gender code: ").strip().lower()

    handicap = read_whole_number("Enter the member's handicap: ")

    member = AmateurMember(name, age, gender, handicap)

    RegistrationStore(records_file).save_amateur(member)

    print(member.registration_summary())

def register_professional_member(records_file):
    """Ask for an amateur's details, save them, and show the fee"""
    name = input("Enter the member's name: ")
    age = read_whole_number("Enter the member's age: ")
    gender = input("Enter the member's gender code: ").strip().lower()

    international = input("International player (yes/no): ").strip().lower()
    while international not in ("yes", "no"):
        international = input("Please enter yes or no: ").strip().lower()

    member = ProfessionalMember(name, age, gender, international == "yes")

    RegistrationStore(records_file).save_professional(member)

    print(f"{member.name} registered. Annual fee: {member.annual_fee():.2f}")

print("Golf Club Membership")

records_file = Path(__file__).with_name("registrations.csv")

while True:
    print("\n1. Register an amateur member")
    print("2. View saved registrations")
    print("3. Exit")
    print("4. Register a professional member")
    print("5. Find a member by name")

    choice = input("Choose an option: ").strip()

    if choice == "1":
        register_amateur_member(records_file)
    elif choice == "2":
        show_saved_registrations(records_file)
    elif choice == "3":
        break
    elif choice == "4":
        register_professional_member(records_file)
    elif choice == "5":
        name = input("Enter the member's name: ")
        matches = RegistrationStore(records_file).find_by_name(name)
        if matches:
            for member in matches:
                print(member.registration_summary())
        else:
            print("No matching member found.")
    else:
        print("Please choose 1, 2, 2, 4, or 5.")
    


    
