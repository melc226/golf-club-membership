"""Save and find registrations in the club's CSV file."""

import csv
from members import AmateurMember, ProfessionalMember


class RegistrationStore:
    """Keep track of members saved in the CSV file."""

    def __init__(self, path):
        """Remember where the CSV file is stored"""
        self.path = path

    def save_amateur(self, member):
        """Add an amateur member to the file"""
        with self.path.open("a", encoding="utf-8", newline="") as file:
            csv.writer(file).writerow(member.to_csv_row())

    def save_professional(self, member):
        """Add a professional member to the file"""
        with self.path.open("a", encoding="utf-8", newline="") as file:
            csv.writer(file).writerow(member.to_csv_row())

    def load_members(self):
        """Read the file and rebuild the saved members"""
        members = []
        if not self.path.exists():
            return members

        with self.path.open("r", encoding="utf-8", newline="") as file:
            for row in csv.reader(file):
                if len(row) == 4:
                    name, age, gender, handicap = row
                    member = AmateurMember(name, int(age), gender, int(handicap))
                elif len(row) == 5 and row[0] == "professional":
                    _, name, age, gender, international = row
                    member = ProfessionalMember(
                        name, int(age), gender, international == "yes"
                    )
                else:
                    continue

                members.append(member)

        return members

    def find_by_name(self, name):
        """Find every member with this name, ignoring capital letters"""
        search_name = name.strip().casefold()
        return [
            member
            for member in self.load_members()
            if member.name.strip().casefold() == search_name
        ]
