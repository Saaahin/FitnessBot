from intro import print_banner
from ai import *
def menu(user,weight,height,age,gender):
    print ("\033[38mДобро пожаловать в\033[31m fitness bot\033[38m.  ")
    print_banner("menu")
    print ("\033[38m 1 - Get a programm \n 2 - Getting an advance \n 3 - Receive a diet \n 4 - Calculate calories \n 5 - \033[31mLeave")
    choice = input("Choice: ")
    if choice == "1":
        print("===\033[33m Выбирайте \033[38m=== \n\033[34m1. Gain Muscle \n\033[31m2. Lose Weight")
        aim_choice = input("\033[38m1 or 2 ? - ")
        if aim_choice == "1":
            aim = "Gain muscle"
            program(weight, height, age, gender, aim)
            menu(user, weight, height, age, gender)
        elif aim_choice == "2":
            aim = "Lose Weight"
            program(weight, height, age, gender, aim)
    if choice == "2":
        print("===\033[33m Выбирайте \033[38m=== \n\033[34m1. Gain Muscle \n\033[31m2. Lose Weight")
        aim_choice = input("1 or 2 ? - ")
        if aim_choice == "1":
            aim = "Gain muscle"
            advance(weight, height, age, gender, aim)
            menu(user, weight, height, age, gender)
        elif aim_choice == "2":
            aim = "Lose Weight"
            advance(weight, height, age, gender, aim)
            menu(user, weight, height, age, gender)
    if choice == "3":
        print("===\033[33m Выбирайте \033[38m=== \n\033[34m1. Gain Muscle \n\033[31m2. Lose Weight")
        aim_choice = input("1 or 2 ? - ")
        if aim_choice == "1":
            aim = "Gain muscle"
            diet(weight,height,age,gender,aim)
            menu(user, weight, height, age, gender)
        elif aim_choice == "2":
            aim = "Lose Weight"
            diet(weight, height, age, gender, aim)
            menu(user, weight, height, age, gender)
        else:
            print ("\033[38mERROR/WRONG DATA")
            menu(user,weight,height,age,gender)
    if choice == "4":
        print("===\033[33m Выбирайте \033[38m=== \n\033[34m1. Gain Muscle \n\033[31m2. Lose Weight")
        aim_choice = input("1 or 2 ? - ")
        if aim_choice == "1":
            aim = "Gain muscle"
            food = input("Напишите сюда что вы ели за сегодня и по сколько граммов - ")
            calculate(food,aim)
            menu(user, weight, height, age, gender)
        elif aim_choice == "2":
            aim = "Lose Weight"
            food = input("Напишите сюда что вы ели за сегодня и по сколько граммов - ")
            calculate(food,aim)
            menu(user, weight, height, age, gender)
    if choice == "5":
        print("До свидания! ")




