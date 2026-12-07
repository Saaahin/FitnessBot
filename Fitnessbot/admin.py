from data import *
from intro import print_banner
def search():
    data = load_users()
    target = input("Enter the name of the username: ").strip().capitalize()
    for user in data:
        if user.get("name") == target:
            print("\033[32mUSER FOUNDED!\033[38m")
            print(
                f"========USER==========\nName: {user["name"]}\nPassword: {user["password"]}\nData: {user["weight"]}kg, {user["height"]}cm, {user["gender"]}")
            return
        else:
            continue
    print("\033[31mUser not found.\033[38m")
def change_data(target_name):
    data = load_users()
    target_name = target_name.strip().lower()
    for user in data:
        if user.get("name").strip().lower() == target_name:
           print("\033[33m1. Change name\n2. Change Password\n3. Change Age\n4. Change Height\n5. Change Weight\n6. Change Gender\033[0m")
        else:
            continue

        choice = input("choice: ").strip()
        if choice == "1":
            new_name = input("New username: ").strip().capitalize()
            if new_name:
                user["name"] = new_name
            else:
                print("\033[31mName cannot be empty.\033[0m")
                return
        elif choice == "2":
            new_password = input("New password: ").strip()
            if new_password:
                user["password"] = new_password
            else:
                print("\033[31mPassword cannot be empty.\033[0m")
                return
        elif choice == "3":
           try:
               new_age = int(input("New age: ").strip())
               user["age"] = new_age
           except ValueError:
              print("\033[31mAge must be a number.\033[0m")
              return
        elif choice == "4":
            try:
                new_height = float(input("New height: ").strip())
                user["height"] = new_height
            except ValueError:
                print("\033[31mHeight must be a number.\033[0m")
                return
        elif choice == "5":
            try:
                new_weight = float(input("New weight: ").strip())
                user["weight"] = new_weight
            except ValueError:
                print("\033[31mWeight must be a number.\033[0m")
                return
        elif choice == "6":
            new_gender = input("New gender: ").strip().capitalize()
            if new_gender:
                user["gender"] = new_gender
            else:
                print("\033[31mGender cannot be empty.\033[0m")
                return
        else:
            print("\033[31mInvalid choice.\033[0m")
            return
        save_users(data)
        print("\033[32mChanged successfully!\033[0m")
        return
    print(f"\033[31mUser '{target_name}' not found.\033[0m")

def show_users():
    data = load_users()
    for user in data:
        print(f"========USER==========\nName: {user["name"]}")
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
        print(" 1. \033[33mShow all users \n \033[38m2. \033[33mDelete user \n \033[38m3. \033[33mChange user's data \033[38m \n 4. \033[33mSearch user \n\033[38m ")
        choice = input("Choice: ")
        if choice == "1":
            show_users()
        elif choice == "2":
            user =  input("User: ")
            delete_user(user)
        elif choice == "3":
            user = input("User: ")
            change_data(user)
        elif choice == "4":
            search()
        elif choice == "5":
            pass
        else:
            print("Choice unknown.")

