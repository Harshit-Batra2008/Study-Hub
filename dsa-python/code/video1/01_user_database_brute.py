"""
Reconstructed from narration (verify) - Jovian notebook returned HTTP 502.
Video 1 (freeCodeCamp / Jovian DSA in Python by Aakash N S, video ID: pkYVOmU3MgA)
Section: Lesson 2 - Problem Statement, Python Classes, and Brute-Force UserDatabase
Timestamps: 02:40:35 - 03:00:11 (t=9635 - t=10811)
"""


class User:
    """Represents a user profile with username, name, and email."""

    def __init__(self, username, name, email):
        self.username = username
        self.name = name
        self.email = email
        print("User created!")

    def introduce_yourself(self, guest_name):
        print(f"Hi {guest_name}, I'm {self.name}! Contact me at {self.email}.")

    def __repr__(self):
        return f"User(username='{self.username}', name='{self.name}', email='{self.email}')"

    def __str__(self):
        return self.__repr__()


class UserDatabase:
    """Brute-force in-memory user store backed by a sorted Python list."""

    def __init__(self):
        self.users = []

    def insert(self, user):
        i = 0
        while i < len(self.users):
            if self.users[i].username > user.username:
                break
            i += 1
        self.users.insert(i, user)

    def find(self, username):
        for user in self.users:
            if user.username == username:
                return user
        return None

    def update(self, user):
        target = self.find(user.username)
        if target is not None:
            target.name = user.name
            target.email = user.email

    def list_all(self):
        return self.users


if __name__ == "__main__":
    # Sample user objects mentioned in the lecture
    aakash = User("aakash", "Aakash Rai", "aakash@example.com")
    biraj = User("biraj", "Biraj Das", "biraj@example.com")
    hemanth = User("hemanth", "Hemanth Jain", "hemanth@example.com")
    jadhesh = User("jadhesh", "Jadhesh Verma", "jadhesh@example.com")
    siddhant = User("siddhant", "Siddhant Sinha", "siddhant@example.com")
    sonaksh = User("sonaksh", "Sonaksh Kumar", "sonaksh@example.com")
    vishal = User("vishal", "Vishal Goel", "vishal@example.com")

    hemanth.introduce_yourself("David")

    database = UserDatabase()
    database.insert(hemanth)
    database.insert(aakash)
    database.insert(siddhant)

    user = database.find("siddhant")
    assert user is not None and user.username == "siddhant"

    database.update(User("siddhant", "Siddhant U", "siddhantu@example.com"))
    updated = database.find("siddhant")
    assert updated is not None and updated.name == "Siddhant U"

    database.insert(biraj)
    ordered_usernames = [u.username for u in database.list_all()]
    assert ordered_usernames == ["aakash", "biraj", "hemanth", "siddhant"]

    print("Listed usernames:", ordered_usernames)
    print("01_user_database_brute.py: ALL CHECKS PASSED")
