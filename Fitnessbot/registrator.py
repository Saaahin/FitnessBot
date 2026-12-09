from intro import print_banner
import json
from menu import menu
def password_check(password: str) -> bool:
    return len(password) >= 8
def get_aim(choice: str) -> str:
    if choice == "1":
        return "Lose Weight"
    if choice == "2":
        return "Gain Muscle"
    return "Unknown"
def registrate():
   print_banner("registrator")
   name = input("\033[31m Name: ")
   password = input(" Password: ")
   weight = float(input("\033[31m Weight in kilograms: "))
   height = float(input("\033[31m Height in centimeters: "))
   age = int(input(" Age: "))
   gender = str(input(" Gender(Male/Female): ")).capitalize()
   if gender != "Male":
       if gender != "Female":
            print("\033[38mERROR/WRONG DATA")
            registrate()
   data = {
       "name": name,
       "weight": weight,
       "height": height,
       "password": password,
       "age": age,
       "gender": gender
   }
   try:
       with open("users_data.json", "r") as File:
           users = json.load(File)
   except (FileNotFoundError, json.JSONDecodeError):
       users = []
   users.append(data)
   with open("users_data.json", "w") as file:
       json.dump(users, file, indent=4)
   print("\033[32mREGISTRATION COMPLETE")
   menu(data["name"], data["weight"], data["height"], data["age"], data["gender"]  )
if __name__ == "__main__":
    registrate()
