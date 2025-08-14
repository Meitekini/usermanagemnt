from usermanager.usermanager import UserManager

def main():
	manager = UserManager()
	while True:
		print("\n User Management Menu")
		print("1. Register User")
		print("2. Login")
		print("3. Update User")
		print("4. Delete User")
		print("5. List Users")
		print("6. Exit")

		choice = input("Enter your chioce (1-6): ")

		if choice == "1":
			print("Enter your details below to register")
			username = input("Enter username: ")
			email = input("Enter email: ")
			password = input("Enter password: ")
			confirm_password = input("Confirm  password: ")

			if password != confirm_password:
				print("password do not match")
				return False
			
			manager.register_user(username, password, email)
		elif choice == "2":
			print("Enter your username and password to log in\n")
			max_attempts = 3
			attempts = 0

			while attempts < max_attempts:
				username = input("Enter username (or type 'cancel' to exit login): ")
				if username.lower() == "cancel":
					print("Login Cancelled")
					break

				password = input("Enter Password: ")
				result = manager.login(username, password)
				print(result)

				if result == "Login successful":
					current_user = manager.users[username]
					print(f"Logged in as {current_user.username} ")
					break
				else:
					attempts += 1
					remaining = max_attempts - attempts
					if remaining > 0:
						print(f"Invalid credentials. {remaining} attempt(s) remaining.")																
					else:
						print("Too many failed attempts. Login locked for this session.")		

		elif choice == "3":
			username = input("Enter username to update: ")
			new_email = input("Enter new email (leave blank to skip): ")
			new_password = input("Enter new password (leave blank t skip): ")
			manager.update_user(username, new_email if new_email else None, new_password if new_password else None)
		elif choice == "4":
			username = input("Enter username to delete: ")
			manager.delete_user(username)
		elif choice == "5":
			manager.list_users()
		elif choice == "6":
			print("Exiting User Management System. See You Again!")
			break
		else:
			print("Invalid choice. Please try again.")


if __name__ == '__main__':
	main()