from tkinter import *
from tkinter import messagebox
root=Tk()
root.geometry("400x400")
def msg():
    messagebox.showinfo("Alert","Virus detected!")
btn=Button(root,text="scan for virus",command=msg)
btn.place(x=40,y=80)
root.mainloop()
