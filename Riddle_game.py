from tkinter import *
import random
from tkinter import messagebox

root = Tk()
root.geometry("1000x1000")
root.title("Jumbled word game")

Title = Label(text="Jumbled word game", fg="black",bg="Dark blue",padx=40,pady=35,font=("Comic sans fe",23, "bold"))
Text_input = Text(padx=5,height=5)
check = Button(text="Check",padx=10,pady=10,fg="yellow",bg="Black",font=("comic sans fe",24))


answer = ["piano","towel","bottle","Needle","Water","Clock"]

Riddle = ["What has keys but no locks?","What gets wetter as it dries?","What has a neck but no head?","What has one eye but cannot see?","What runs but never walks?","What has hands but cannot clap?"]

Word = random.choice(Riddle)
Count = Riddle.index(Word)
    

def checks():
        print(Text_input.get("1.0",END).strip())
        print(answer[Count].strip())
        if Text_input.get("1.0",END).strip() == answer[Count].strip():
            messagebox.showinfo("you right", "thats the correct answer")
        else:
            messagebox.showerror("you wrong", "that is thy wrong answer")

check.config(command=checks)

Scramb_word = Label(text=Word,padx=10,pady=10,font=("Arial",24))

Title.pack()
Scramb_word.pack()
Text_input.pack()
check.pack()
root.mainloop()