from tkinter import *
from tkinter.filedialog import *

def new_file():
    text_area.delete(1.0, END)

def save_file():
    f = askaveasfile(mode = "w", defaultextension = ".txt", filetypes = [('Text files', '.txt')])
    text_save = str(text_area.get(1.0, END))
    f.write(text_save)
    f.close()

def maker():
    help_view = Toplevel(window) # 따로 메시지창 띄우기용 
    help_view.geometry("300x50")
    help_view.title("만든이")
    lb = Label(help_view, text = "강윤호가 만든 메모장입니다.")
    lb.pack()


window = Tk() #창 생성
window.title("Notepad")
window.geometry("400x400")
window.resizable(True,True)

menu = Menu(window)
menu_1 = Menu(menu, tearoff=0)
menu_1.add_command(label="새파일")
menu_1.add_command(label="저장")
menu_1.add_separator()
menu_1.add_command(label="종료", command=window.destroy)
menu.add_cascade(label="파일", menu=menu_1)

menu_2 = Menu(menu, tearoff=0)
menu_2.add_command(label="만든이")
menu.add_cascade(label="만든이", menu=menu_2)

text_area = Text(window)
window.grid_rowconfigure(0, weight=1)
window.grid_columnconfigure(0, weight=1)
text_area.grid(sticky = N + E + S + W)


window.config(menu=menu)
window.mainloop()