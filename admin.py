class Admin:

    def __init__(self, username, password):
        self.username = username
        self.password = password

    def login(self, username, password):

        return (
            username == self.username
            and password == self.password
        )

    def display_menu(self):

        print("\n========== ADMIN MENU ==========")
        print("1. View Doctors")
        print("2. Add Doctor")
        print("3. Update Doctor")
        print("4. View Patients")
        print("5. Logout")