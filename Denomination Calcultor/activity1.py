from tkinter import *
root=Tk()
root.title("Denomination Calculator")
root.geometry("400x400")
def topwindow():
    top=Toplevel()
    top.title("Denomination Calculator")
    top.configure(bg="grey")
    top.geometry("400x400")
    l1=Label(top,text="Enter the amount",bg="lightblue")
    e1=Entry(top)
    lbl=Label(top,text="Here are the number of notes for each   denominations",bg="lightblue")
  
    lb1=Label(top,text="500",bg="lightblue")
    lb2=Label(top,text="200",bg="lightblue")
    lb3=Label(top,text="100",bg="lightblue")
    e2=Entry(top)
    e3=Entry(top)
    e4=Entry(top)
    def calculate():
        amount=int(e1.get())
        note500=amount//500
        note200=(amount%500)//200
        note100=((amount%500)%200)//100
        e2.delete(0,END)
        e3.delete(0,END)
        e4.delete(0,END)
        e2.insert(0,note500)
        e3.insert(0,note200)
        e4.insert(0,note100)
            
    b=Button(top,text="Calculate",command=calculate)
    l1.place(x=50,y=50)
    e1.place(x=200,y=50)
    b.place(x=150,y=80)
    lbl.place(x=50,y=120)
    lb1.place(x=50,y=150)
    e2.place(x=200,y=150)
    lb2.place(x=50,y=200)
    e3.place(x=200,y=200)
    lb3.place(x=50,y=250)
    e4.place(x=200,y=250)



Button(root,text="Open Denomination Calculator",command=topwindow).pack()
root.mainloop()
