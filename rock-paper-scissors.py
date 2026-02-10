import tkinter,random,tkinter.messagebox
bg=tkinter.Tk()
options=["rock","paper","scissors"]
def button_pressed(userselected):
    print(userselected)
    
    comp=random.choice(options)
    if comp=="rock" and userselected=="paper":
        tkinter.messagebox.showinfo(("Results"),"you win I picked rock and you chose paper!!!!!!!!!!")
lab1=tkinter.Label(bg,text="rock   paper   scissors",bg="orange",font=("comic Sans MS",50,"italic"))
lab1.grid(row=1,column=1)
rock=tkinter.Button(bg,text="rock",bg="grey",command=lambda:button_pressed("rock"),font=("comic Sans MS",50,"italic"))
rock.grid(row=2,column=2)
paper=tkinter.Button(bg,text="paper",bg="blue",command=lambda:button_pressed("paper"),font=("comic Sans MS",50,"italic"))
paper.grid(row=2,column=3)
scissors=tkinter.Button(bg,text="scissors",bg="red",command=lambda:button_pressed("scissors"),font=("comic Sans MS",50,"italic"))
scissors.grid(row=2,column=4)



bg.mainloop()
