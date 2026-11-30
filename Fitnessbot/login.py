from intro import print_banner
from data import load_users
from menu import menu
def log_in():
  while True:
    print_banner("log in")
    users = load_users()

    name = input("Enter your name: ").strip()
    password = input("Enter your password: ").strip()

    for user in users:
      if user.get("name") == name and user.get("password") == password:
        print("\033[32mLOG IN SUCCESS\033[0m")
        menu(name)
        return True

    print("\033[31mInvalid name or password. Please try again.\033[0m\n")
