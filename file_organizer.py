import os
import shutil 
import customtkinter as ctk
from tkinter import filedialog

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

def folderchose():
    global chosedir
   
    listed.set("")
    try:   
        button2.configure(state="normal")
        lista.configure(fg_color="#FFD7A6",text_color="#A4193D")
        listed.set("")



        chosedir = filedialog.askdirectory(title= "SELECT FOLDER TO ORGANIZE")

        if not chosedir:
            listed.set("NO FOLDER SELECTED!")
            lista.configure(fg_color="#A4193D",text_color="#FFDFB9")
            button2.configure(state="disabled")
            return
        
        button2.configure(state="normal")
        lista.configure(fg_color="#FFD7A6",text_color="#A4193D")
        listed.set(f"SELECTED FOLDER: {chosedir}")

    except Exception as e:

        lista.configure(fg_color="#A4193D",text_color="#FFDFB9")
        listed.set(f"ERROR: {str(e)}")
        button2.configure(state="disabled")


def main():
    global chosedir
    dial.set("")


    try:
        if not os.path.exists(chosedir):
            lab.configure(fg_color="#A4193D",text_color="#FFDFB9")
            dial.set("THE SELECTED FOLDER DOES NOT EXIST.")
            return


        lab.configure(fg_color="#FFD7A6",text_color="#A4193D")  


        for i in os.listdir(chosedir):
            route = os.path.join(chosedir, i)
        

            if os.path.isfile(route):
                kit = i.split(".")[-1]
                aim = os.path.join(chosedir, kit)
                os.makedirs(aim, exist_ok=True)
                shutil.move(route,os.path.join(aim,i))


        lab.configure(fg_color="#FFD7A6",text_color="#A4193D")
        dial.set(f"{chosedir} ORGANIZED SUCCESSFULLY")

    except:
        lab.configure(fg_color="#A4193D",text_color="#FFDFB9")
        dial.set("SOMETHING WENT WRONG, CHECK YOUR SELECTION!")



win = ctk.CTk()
win.geometry("740x160")
win.title("LEAN YOUR FILES")
win.configure(fg_color="#FFDFB9")

button1= ctk.CTkButton(win, command=folderchose, text="SELECT FOLDER",fg_color="#A4193D",text_color="#FFDFB9",hover_color="#D3043B",width=130,height = 40,corner_radius=10)
button1.grid(pady=20,padx=20,row=2,column=1)

listed=ctk.StringVar()
lista= ctk.CTkLabel(win,textvariable=listed,text_color="#A4193D",width=530,height=40,fg_color="#FFD7A6",corner_radius=10)
lista.grid(pady=20,padx=20,column=2,row=2)

button2= ctk.CTkButton(win, command=main, text="ORGANIZE",fg_color="#A4193D",text_color="#FFDFB9",hover_color="#D3043B",width=130,height = 40, corner_radius=10)
button2.grid(pady=20,padx=20,row=3,column=1)
button2.configure(state="disabled")

dial=ctk.StringVar()
lab= ctk.CTkLabel(win,textvariable=dial,width=530,text_color="#A4193D",height=40,fg_color="#FFD7A6",corner_radius=10)
lab.grid(pady=20,padx=20,column=2,row=3)







win.mainloop()

