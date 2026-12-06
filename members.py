"""Golf club members types and how their fees are calculated"""

class Member:
    """Hold the details and fee rules shared by all members"""


    # keep __innit__ and the other methods here
    def __init__(self, name, age, gender):
        """Set the member's name, age, and gender code"""
        self.name = name
        self.age = age
        self.gender = gender

    def age_multiplier(self):
        """Work out how age changes the fee"""
        if self.age < 18:
            return 0.5
        elif self.age > 65:
            return 0.7
        return 1.0

    def gender_multiplier(self):
        """"Work out how the gender code changes the fee"""
        if self.gender == "f":
            return 0.9
        return 1.0

    def annual_fee(self):
        """Calculate the fee before any amateur or professional adjustment"""
        return 1000 * self.age_multiplier() * self.gender_multiplier()

    def fee_summary(self):
        """Show the member's name and fee on their handicap"""
        return f"{self.name}: {self.annual_fee():.2f}"

class AmateurMember(Member):
    """A member whose fee also depends on their handicap"""

    def __init__(self, name, age, gender, handicap):
        """Set up the member and save their handicap"""
        super().__init__(name, age, gender)
        self.handicap = handicap

    def handicap_multiplier(self):
        """Return 1.5 for handicaps above 27, or 1.0 otherwise"""
        if self.handicap > 27:
            return 1.5
        return 1.0

    def annual_fee(self):
        """Calculate the fee with the handicap rule applied"""
        return super().annual_fee() * self.handicap_multiplier()

    def to_csv_row(self):
        """"Put the amateur details into a row for the CSV file"""
        return [self.name, self.age, self.gender, self.handicap]

    def registration_summary(self):
        """Build a confirmation with the name, handicap, and fee"""
        fee = self.annual_fee()
        return (
            f"{self.name} registered. Handicap: {self.handicap}. Annual fee: {fee:.2f}"
        )

class ProfessionalMember(Member):
    """A member whose fee depends on whether they play internationally"""

    
    def __init__(self, name, age, gender, is_international):
        """Set up the member and record whether they play internationally"""
        super().__init__(name, age, gender)
        self.is_international = is_international = is_international

    def professional_multiplier(self):
        """Return 5 for international players and 3 other professionals"""
        return 5 if self.is_international else 3

    def annual_fee(self):
        """Calculate the fee using the professional rate"""
        return super().annual_fee() * self.professional_multiplier()

    def registration_summary(self):
        """Build a confirmation with the name and fee"""
        return f"{self.name} registered. Annual fee: {self.annual_fee():.2f}"

    def to_csv_row(self):
        """Put the professional's details into a row for the CSV file"""
        international = "yes" if self.is_international else "no"
        return ["professional", self.name, self.age, self.gender, international]
