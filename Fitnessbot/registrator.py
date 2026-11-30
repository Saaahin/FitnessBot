from Fitnessbot.intro import print_banner
import json
from menu import menu
def registrate():
   print_banner("registrator")
   name = input("\033[31m Name: ")
   password = input(" Password: ")
   weight = int(input("\033[31m Weight in kilograms: "))
   height = int(input("\033[31m Height in centimeters: "))
   data = {
       "name": name,
       "weight": weight,
       "height": height,
       "password": password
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
   menu(name)
if __name__ == "__main__":
    registrate()