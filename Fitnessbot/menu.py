from intro import print_banner
from ai import *
def menu(user):
    print ("Добро пожаловать в \033[31m fitness bot \033[38m. Перед тем как \n начатьб заполните анкету пожалуйста. ")
    print("\t\t\033[33m=======\033[34mАНКЕТА\033[33m=======\033[38m")
    def get_data():
        weight = input("\033[38mWeight in kilograms: ")
        if weight == "":
            print("ERROR")
            get_data()
        else:
            height = input("Height in meters: ")
            if height == "":
                print("ERROR")
                get_data()
            else:
                age = input("Age:")
                if age == "":
                    print ("ERROR")
                    get_data()
                else:
                    gender = input("Gender(Male/Female): ")
                    if gender == "":
                        print ("ERROR")
                        get_data()
                    else:
                        print_banner("menu")
    print ("\033[38m 1 - Get a programm \n 2 - Getting an advance \n 3 - Receive a diet \n 4 - Calculate calories")

