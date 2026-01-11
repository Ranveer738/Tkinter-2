from tkinter import *
root=Tk()
root.geometry("1000x1000")
root.title("Main Window")
def topwin():
    top=Toplevel()
    top.geometry("290x290")
    top.title("Top window")
    label=Label(top,text="this label is on top level window")
    label.pack()
    top.mainloop()
lab=Label(root,text="this label is on root window")
btn=Button(root,text="click me!",command=topwin)
btn.place(x=40,y=360)
root.mainloop()

