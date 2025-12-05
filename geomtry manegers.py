from tkinter import*
root=Tk()
root.title("Number Pad")
root.geometry("250x300")
numbers=[[9, 8, 7],[6, 5, 4],[3, 2, 1],["-", 0, "&"]]
for i in range(4):
    root.columnconfigure(i, weight=1, minsize=75)
    root.rowconfigure(i, weight=1, minsize=75)
    for j in range(3):
        frame=Frame(root,relief=SUNKEN,borderwidth=5)
        frame.grid(row=i, column=j)
        label=Label(frame,text=numbers[i][j], bg="blue")
        label.pack(padx=5, pady=5)
root.mainloop()

