'''
import tkinter as tk
def show_page(frame):
    home_page.pack.forget()
    course_page.pack_forget()
    registration_page.pack_forget()
    frame.pack(fill="both", extend=True)

root=tk.Tk()
root.title("Window 1")
root.geometry("300x300")

main_menu=tk.Menu(root)
f1=tk.Menu(main_menu)
f1.add_command(label="Open")
f1.add_command(label="Save")
f1.add_separator()
f1.add_command(label="Exit", command=root.destroy)
main_menu.add_cascade(label="File",menu=f1)

f2=tk.Menu(main_menu)
f2.add_command(label="courses",command=show_page(course_page))
f2.add_command(label="registration")
main_menu.add_cascade(label="services",menu=f2)
root.config(menu=main_menu)

home_page=tk.Frame(root)
l1=tk.Label(home_page, text="Home page")
l1.pack()
b=tk.Button(home_page,text="ok", command=on_click)
b.pack()

course_page=tk.Frame(root)
l2=tk.Label(course_page,text="Registration page")
l2.pack()


l3=tk.Label(registration_page)

root=tk.Tk()
root.title("Window 1")
root.geometry("300x300")

b=tk.Button(root, text="ok",command=on_click)
b.pack()

root.mainloop()
'''
'''
import tkinter as tk
def on_click():




root=tk.Tk()
root.title("Fitness Intake Panel")
root.geometry("300x300")

e= tk.Entry(root)
e.pack()
b=tk.Button(root, text="Ok",command=on_click)
b.pack()
root.mainloop()
'''
import tkinter as tk
def update_label():
    l.config(text=color+ " was selected")

root=tk.Tk()
root.title("Window 1")
root.geometry("300x300")

main_menu=tk.Menu(root)
f1=tk.Menu(main_menu)
f1.add_command(label="Red", command=lambda:display("Red"))
f1.add_command(label="Blue", command=lambda:display("Blue"))

main_menu.add_cascade(label="colors", menu=f1)

root.config (menu=main_menu)
l=tk.Label(root, text="No color was selected")
l.pack()          
