import tkinter as tk
import json
from registr import *

def journal_show():
    journal = tk.Tk()
    journal.title("Журнал преподавателя")
    journal.geometry("800x500")
    journal.resizable(False, False)
    with open("students.json", "r", encoding="utf-8") as file:
       data = json.load(file)




    entries = []


    def average(grades):
       if len(grades) == 0:
           return 0
       return round(sum(grades) / len(grades), 1)


    def show_student(student, i):
       y = 120 + i * 45
       name = tk.Label(
           journal,
           text=student["name"]
       )
       name.place(x=130, y=y)
       grade = tk.Entry(journal, width=15)
       grade.place(x=400, y=y)
       entries.append(grade)
       avg = tk.Label(
           journal,
           text=average(student["grades"])
       )
       avg.place(x=690, y=y)


    def add_student():
       name = new_entry.get()
       if name != "":
           data["students"].append({
               "name": name,
               "grades": []
           })
           i = len(data["students"]) - 1
           show_student(data["students"][i], i)
           save_json()
           new_entry.delete(0, tk.END)


    def save_json():
       with open("students.json", "w", encoding="utf-8") as file:
           json.dump(
               data,
               file,
               ensure_ascii=False,
               indent=4
           )


    def save_grades():
       i = 0

       for entry in entries:
           value = entry.get()
           if value != "" and not value.isdigit():
               return
           if value != "" and (int(value) < 1 or int(value) > 12):
               return
       # Добавляем оценки
       for entry in entries:
           value = entry.get()
           if value != "":
               data["students"][i]["grades"].append(int(value))
               entry.delete(0, tk.END)
           i = i + 1

       save_json()

       i = 0
       for student in data["students"]:
           y = 120 + i * 45
           avg = tk.Label(
               journal,
               text=average(student["grades"])
           )
           avg.place(x=690, y=y)
           i = i + 1


    title = tk.Label(
       journal,
       text="Журнал студентов",
       font=("Arial", 24)
    )
    title.place(x=290, y=30)


    tk.Label(journal, text="Студент").place(x=130, y=85)
    tk.Label(journal, text="Оценка 1-12").place(x=400, y=85)
    tk.Label(journal, text="Средний балл").place(x=680, y=85)

    i = 0
    for student in data["students"]:
       show_student(student, i)
       i = i + 1


    tk.Label(
       journal,
       text="Новый студент:"
    ).place(x=120, y=410)
    new_entry = tk.Entry(journal, width=20)
    new_entry.place(x=260, y=410)


    tk.Button(
       journal,
       text="Добавить",
       command=add_student
    ).place(x=420, y=407)


    tk.Button(
       journal,
       text="Сохранить оценки",
       command=save_grades
    ).place(x=330, y=455)

    journal.mainloop()


