from intro import print_banner
from ai import *
def menu(user,weight,height,age,gender,aim):
    print ("\033[38mWelcome to\033[31m fitness bot\033[38m.  ")
    print_banner("menu")
    print(
        "\033[38m 1 - Get a programm \n 2 - Getting an advance \n 3 - Receive a diet \n 4 - Calculate calories \n 5 - \033[31mLeave")
    choice = input("Choice: ")
    if choice == "1":
        program(weight, height, age, gender, aim)
        menu(user, weight, height, age, gender)
    if choice == "2":
        advance(weight, height, age, gender, aim)
        menu(user, weight, height, age, gender)
    if choice == "3":
        diet(weight, height, age, gender,aim)
        menu(user, weight, height, age, gender)
    if choice == "4":
        calculate(weight, height, age, gender,aim)
        menu(user, weight, height, age, gender)
    if choice == "5":
        print("Goodbye! ")






