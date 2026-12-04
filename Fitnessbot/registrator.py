from intro import print_banner
import json
from menu import menu
def registrate():
   print_banner("registrator")
   name = input("\033[31m Name: ").capitalize()
   password = input(" Password: ")
   if len(password) < 8:
       print("The password is too short!")
       registrate()

   weight = float(input("\033[31m Weight in kilograms: "))
   height = float(input("\033[31m Height in centimeters: "))
   age = int(input(" Age: "))
   gender = str(input(" Gender(Male/Female): ")).capitalize()
   if gender != "Male":
       if gender != "Female":
            print("\033[38mERROR/WRONG DATA")
            registrate()
   aim_choice = input(" Aim: (1. Lose Weight 2.Gain Muscle): ")
   if aim_choice == "1":
       aim = "Lose Weight"
   elif aim_choice == "2":
       aim = "Gain Muscle"

   data = {
       "name": name,
       "weight": weight,
       "height": height,
       "password": password,
       "age": age,
       "gender": gender,
       "aim": aim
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
   menu(data["name"], data["weight"], data["height"], data["age"], data["gender"], data["aim"])
if __name__ == "__main__":
    registrate()