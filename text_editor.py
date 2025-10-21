import tkinter as tk
from tkinter import filedialog, messagebox

def newfile():
    text.delete(1.0 , tk.END)

def openfile():
    file_path = filedialog.askopenfilename(defaultextension=".txt", filetypes=[("Text Files","*.txt")])
    if file_path:
        with open(file_path,'r') as file:
            text.delete(1.0,tk.END)
            text.insert(tk.END, file.read())


def savefile():
    file_path = filedialog.asksaveasfilename(defaultextension=".txt", filetypes=[("Text Files","*.txt")])
    if file_path:
        with open(file_path,'w') as file:
            file.write(text.get(1.0, tk.END))
            messagebox.showinfo("info","file saved!!")


root =tk.Tk()
root.title("aayan ka text editor")
root.geometry("800x600")


menu = tk.Menu(root)
root.config(menu=menu)
file_menu = tk.Menu(menu)
menu.add_cascade(label="file", menu=file_menu)
file_menu.add_command(label="new", command=newfile)
file_menu.add_command(label="open", command=openfile)
file_menu.add_command(label="save", command=savefile)
file_menu.add_separator()
file_menu.add_command(label="exit", command=root.quit())

text = tk.Text(root,wrap=tk.WORD,font=("comic sans", 12), fg = "black")
text.pack(expand=tk.YES,fill = tk.BOTH)


root.mainloop()


    







