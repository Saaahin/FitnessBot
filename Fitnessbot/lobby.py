from Fitnessbot.intro import print_banner
from registrator import registrate
from data import load_users
from login import log_in
users = load_users()
def welcome():
    print_banner("Welcome to \n\n\n\n")
    print_banner("Fitness Bot \n\n\n\n")
    print ("\033[31m 1 - Log in \n 2 - Registrate ")
    choice = input("\033[38myour choice: ")
    if choice == "1":
        log_in()
    if choice == "2":
        registrate()
welcome()



