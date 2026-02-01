import os
import tkinter as tk
from tkinter import messagebox
from tkinter import filedialog

class MyBloc:
    def __init__(self):
        self.root = tk.Tk() # Inicio

        self.root.geometry("750x500")
        self.root.title("Bloc de notas")

        #Menu archivo
        self.menubar = tk.Menu(self.root)

        self.filemenu = tk.Menu(self.menubar, tearoff=0)
        self.filemenu.add_command(label="Guardar archivo", command=self.fast_save)
        self.filemenu.add_command(label="Guardar Como", command=self.open_savewindow)
        self.filemenu.add_command(label="Abrir archivo", command=self.open_openwindow)

        self.othermenu = tk.Menu(self.menubar, tearoff=0)
        self.othermenu.add_command(label="Salir", command=self.onclosing)
        self.othermenu.add_command(label="Borrar texto", command=self.cleartext)

        self.menubar.add_cascade(menu=self.filemenu, label="Archivo")
        
        self.menubar.add_cascade(menu=self.othermenu, label="Otro")
        self.root.config(menu=self.menubar)

        #Resto gui
        self.label = tk.Label(self.root, text="archivo sin guardar*", font=("Arial", 16), background="Gray")
        self.label.pack(padx="20", pady="10")

        self.textbox = tk.Text(self.root, font=("Arial", 16))
        self.textbox.pack(padx="20", pady="20")

        self.clearbutton = tk.Button(self.root, text="Borrar", height=3,font=("Arial", 16))
        self.clearbutton.pack(padx="20")

        #Protocolos
        self.root.protocol("WM_DELETE_WINDOW", self.onclosing)

        #variables
        self.pathentry = ""
        self.pathentryname = ""

        self.openentry = ""
        self.openentryname = ""

        self.actualfile = ""

        self.root.mainloop() # Final

    def change_actualfile(self, actualfile):
        if actualfile == "archivo sin guardar*":
            self.label.config(text=actualfile)
            self.actualfile = ""
            print("xd")
        else:
            self.label.config(text=actualfile)
            self.actualfile = actualfile

    def cleartext(self):
        self.textbox.delete(1.0, tk.END)
        self.change_actualfile("archivo sin guardar*")

    def onclosing(self):
        if messagebox.askyesno(title="Salir?", message="Desea salir?\nLos archivos no guardados podrian perderse"):
            self.root.destroy()
        
    #Save file
    def fast_save(self):
        if self.actualfile == "":
            print("no habia archivo abierto previamente")
            self.open_savewindow()
        else:
            content = self.textbox.get(1.0, tk.END)
            with open(self.actualfile, "w") as file:
                file.write(content)



    def open_savewindow(self):
        new = tk.Toplevel(self.root)

        new.geometry("250x250")
        new.title("Guardar")

        label1 = tk.Label(new, text="Ubicacion donde guardar el archivo:", font=("Arial", 10))
        label1.pack(padx="20", pady="10", fill="x")

        self.pathentry = tk.Entry(new, font=("Arial", 16))
        self.pathentry.pack(padx="20", fill="x")

        #Botones
        buttonframe = tk.Frame(new) # Inicio
        buttonframe.columnconfigure(0, weight=0)

        yesbutton = tk.Button(buttonframe, text="Guardar", font=("Arial", 12), command=self.savefile)
        yesbutton.grid(row=0, column=0, sticky=tk.W + tk.E, padx="10", pady="10")

        yesbutton = tk.Button(buttonframe, text="Cancelar", font=("Arial", 12), command=new.destroy)
        yesbutton.grid(row=0, column=1, sticky=tk.W + tk.E, padx="10", pady="10")

        buttonframe.pack() # Final


    def savefile(self):
        content = self.textbox.get(1.0, tk.END)
        path = self.pathentry.get()

        with open(path, "w") as file:
            file.write(content)
            self.change_actualfile(file.name)
            print(file.name)

    #Open file

    def open_openwindow(self):
        op = tk.Toplevel(self.root)

        op.geometry("250x250")
        op.title("Abrir")

        savepathlabel = tk.Label(op, text="Ubicacion del archivo a abrir:", font=("Arial", 10))
        savepathlabel.pack(padx="20", pady="10", fill="x")
        self.openentry = tk.Entry(op, font=("Arial", 16))
        self.openentry.pack(padx="20", fill="x")

        #Botones
        buttonframe = tk.Frame(op) # Inicio
        buttonframe.columnconfigure(0, weight=0)

        yesbutton = tk.Button(buttonframe, text="Abrir", font=("Arial", 12), command=self.openfile)
        yesbutton.grid(row=0, column=0, sticky=tk.W + tk.E, padx="10", pady="10")

        yesbutton = tk.Button(buttonframe, text="Cancelar", font=("Arial", 12), command=op.destroy)
        yesbutton.grid(row=0, column=1, sticky=tk.W + tk.E, padx="10", pady="10")

        buttonframe.pack() # Final

    def openfile(self):
        path = self.openentry.get()

        with open(path, "r") as file:
            self.textbox.delete(1.0, tk.END)
            self.change_actualfile(file.name)
            self.textbox.insert(1.0, file.read())

MyBloc()