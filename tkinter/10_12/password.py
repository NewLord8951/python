from tkinter import Tk, Label, Frame, Entry, TOP, LEFT

root = Tk()
root.title("Вход")
root.geometry("500x300")
root.resizable(False, False)

login = Label(root, text="Вход")
login.pack(pady=(15, 5))

frame = Frame(root)
frame.pack()

login_text = Label(root, width=15, text="Логин")
login_text.pack(side=LEFT, padx=(0, 10))

login = Entry(frame, width=20)
login.pack(side=TOP, padx=5, pady=10)

password = Entry(frame, width=20)
password.pack(side=TOP, padx=5)

root.mainloop()