class Person:
    """Represents a user in a social media app."""
    def __init__(self, name, gender, biography, privacy="public"):
        self.name = name
        self.gender = gender
        self.biography = biography
        self.privacy = privacy  # "public" or "private"

    def __str__(self):
        if self.privacy == "private":
            return f"Name: {self.name}\nProfile: Private"
        else:
            return f"Name: {self.name}\nGender: {self.gender}\nBio: {self.biography}\nPrivacy: {self.privacy}"
