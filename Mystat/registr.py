from tkinter import *
from main import *
from tkinter import messagebox
from PIL import Image,ImageTk

window = tk.Tk()
window.geometry("1920x1080")
window.resizable(False, False)
window.iconbitmap("iconM.ico")
window.title("MyStat")

def login():
    name = login_entry.get()
    password = password_entry.get()

    if name == "sama" and password == "teacher2017":
        print("stranica teacher otkrita")
        messagebox.showinfo("Успешный вход!", "Здравствуйте, Сяма!")
        window.destroy()
        journal_show()

    else:
        messagebox.showerror("не успешный вход!", "Не правильный или пароль или логин!")

        return






def show_registor():
    global photo, login_entry, password_entry
    image = Image.open("praviy_fon.png")
    image = image.resize((1050, 1080))
    photo = ImageTk.PhotoImage(image)
    foto = Label(window, image=photo)
    foto.place(x=855, y=0)

    mystat = Label(window, text="MyStat", fg="purple", font=("Arial", 30, "bold"))
    mystat.place(x=20, y=20)

    login_label = Label(window, text="Login", fg="black", font=("Arial", 20, "bold"))
    login_label.place(x=430, y=380)
    login_entry = Entry(window, fg="gray", width=20, font=("Arial", 25, "bold"))
    login_entry.insert(0, "Login*")
    login_entry.place(x=300, y=450)

    password_entry = Entry(window, fg="gray", width=20, font=("Arial", 25, "bold"), show="*")
    password_entry.place(x=300, y=550)

    login_btn = Button(window, text="Login", bg="purple", fg="white", width=18, font=("Arial", 25, "bold"),
                       command=login)
    login_btn.place(x=300, y=650)


show_registor()
mainloop()