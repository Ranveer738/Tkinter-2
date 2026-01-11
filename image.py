from tkinter import *
from PIL import Image,ImageTk
root=Tk()
root.geometry("1000x1000")
root.title("Image Title")
upload=Image.open("makar-sankranti-greeting-with-kites-food_24877-55802.avif")
image=ImageTk.PhotoImage(upload)
label=Label(root,image=image,height=550,width=500)
label.place(x=40,y=360)
root.mainloop()

