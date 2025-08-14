class User:
    def __init__(self, username, password, email):
        self.username = username
        self.password = password
        self.email = email

    def __str__(self):
        return f"Username: {self.username}, Email: {self.email}"


class UserManager:
    def __init__(self):
        self.users = {}

    def register_user(self, username, password, email):
        if username in self.users:
            return "❌ Username already exists."
        self.users[username] = User(username, password, email)
        return "✅ User registered successfully."

    def login(self, username, password):
        user = self.users.get(username)
        if user and user.password == password:
            return "🔓 Login successful."
        return "❌ Invalid credentials."

    def update_user(self, username, new_email=None, new_password=None):
        user = self.users.get(username)
        if not user:
            return "❌ User not found."
        if new_email:
            user.email = new_email
        if new_password:
            user.password = new_password
        return "✅ User updated successfully."

    def delete_user(self, username):
        if username in self.users:
            del self.users[username]
            return "🗑️ User deleted."
        return "❌ User not found."

    def list_users(self):
        if not self.users:
            return "📭 No users found."
        return "\n".join(str(user) for user in self.users.values())


def main():
    manager = UserManager()

    while True:
        print("\n📋 User Management Menu")
        print("1. Register User")
        print("2. Login")
        print("3. Update User")
        print("4. Delete User")
        print("5. List Users")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ")

        if choice == "1":
            username = input("Enter username: ")
            password = input("Enter password: ")
            email = input("Enter email: ")
            print(manager.register_user(username, password, email))

        elif choice == "2":
            username = input("Enter username: ")
            password = input("Enter password: ")
            print(manager.login(username, password))

        elif choice == "3":
            username = input("Enter username to update: ")
            new_email = input("Enter new email (leave blank to skip): ")
            new_password = input("Enter new password (leave blank to skip): ")
            print(manager.update_user(username,
                                      new_email if new_email else None,
                                      new_password if new_password else None))

        elif choice == "4":
            username = input("Enter username to delete: ")
            print(manager.delete_user(username))

        elif choice == "5":
            print(manager.list_users())

        elif choice == "6":
            print("👋 Exiting User Management System. Goodbye!")
            break

        else:
            print("⚠️ Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
