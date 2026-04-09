import tkinter as tk
root = tk.Tk()
root.title("My First GUI")
entry = tk.Entry(root)
entry.pack()
def show():
    print("you entered:", entry.get())

btn = tk.Button(root, text="Click me", command=show)
root.geometry("500x500")
btn.pack()
root.mainloop()
