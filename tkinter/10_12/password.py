from tkinter import Tk, Label, Frame, Entry, Button, Toplevel, filedialog, messagebox
from pathlib import Path

root = Tk()
root.title("Вход")
root.geometry("500x300")
root.resizable(False, False)
root.configure(bg="#03043D")

def windows_2():
    window = Toplevel(bg="#8772FF")
    window.title("Окно")
    window.geometry("500x300")
    window.resizable(False, False)

    window_Label = Label(window, text="Выберите файл", bg="#8772FF", fg="#FFFFFF")
    window_Label.pack(pady=(5, 5))

    def open_file():
        path = filedialog.askopenfilename(parent=window)
        if not path:
            return
        try:
            content = Path(path).read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError) as error:
            messagebox.showerror("Ошибка чтения", str(error), parent=window)

login = Label(root, text="Вход", bg="#03045A", fg="#FFFFFF")
login.pack(pady=(5, 5))

frame = Frame(root, bg="#03045A")
frame.pack()

login_text = Label(frame, width=10, text="Логин", bg="#03045A", fg="#FFFFFF")
login_text.grid(row=1, column=1)

password_text = Label(frame, width=10, text="Пароль", bg="#03045A", fg="#FFFFFF")
password_text.grid(row=2, column=1)

login = Entry(frame, width=20, bg="#03045A", fg="#FFFFFF")
login.grid(row=1, column=2)

password = Entry(frame, width=20, bg="#03045A", fg="#FFFFFF")
password.grid(row=2, column=2)

button_check = Button(root, width=10, text="Проверить", command=lambda: windows_2(), bg="#03045A", fg="#FFFFFF")
button_check.pack()

root.mainloop()