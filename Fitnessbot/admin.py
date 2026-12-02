from data import *
from intro import print_banner
def show_users():
    data = load_users()
    for user in data:
        print(f"User: {user}")
def delete_user(name):
    data = load_users()
    updated = []
    for user in data:
        if user.get("name") != name:
            updated.append(user)
    save_users(updated)
    print(f"\033[32mUser '{name}' deleted.\033[0m")
def panel():
    print_banner("admin panel ")
    while True:
        print(" 1. \033[33mShow all users \n \033[38m2. \033[33mDelete user \n \033[38m3. \033[33mChange user's data \033[38m ")
        choice = input("Choice: ")
        if choice == "1":
            show_users()
        elif choice == "2":
            user =  input("User: ")
            delete_user(user)
        elif choice == "3":
            pass
        else:
            print("Choice unknown.")
panel()

