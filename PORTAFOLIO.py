from tkinter import *
from tkinter import ttk
import tkinter as tk
import os
from unidad1 import Unidad1
from unidad2 import Unidad2
from unidad3 import Unidad3
from unidad4 import Unidad4
from unidad5 import Unidad5
from unidad6 import Unidad6
from game import Game

class Principal:
    def __init__(self):

        self.ventana = Tk()
        self.ventana.title("ING | MIGUELROSALES")
        self.ventana.geometry("1200x797+380+130")

        self.fondo = tk.PhotoImage(file=os.path.join(os.path.dirname(__file__), "spidermiike.gif"))
        self.img = Label(self.ventana,image=self.fondo)
        self.img.pack()

        self.ventana.resizable(False,False)

        self.style = ttk.Style()
        self.style.configure('Redondo.TButton', borderwidth=90, bordercolor='black', 
                    background='red', foreground='red', 
                    font=('Helvetica', 10, 'bold'), 
                    padding=10, width=25, height=25, 
                    relief='flat', anchor='center', 
                    borderradius=90)
           
        self.style.map('Redondo.TButton',background=[('active', 'black'), ('disabled', 'red')],foreground=[('active', 'blue'), ('disabled', 'red')])

        def game():
            g=Game()
            g.juego_viborita()

        def unidad1():
            self.ventana.iconify()
            self.u1=Unidad1(self.ventana)

        def unidad2():
            self.ventana.iconify()
            self.u2=Unidad2(self.ventana)

        def unidad3():
            self.ventana.iconify()
            self.u3=Unidad3(self.ventana)

        def unidad4():
            self.ventana.iconify()
            self.u4=Unidad4(self.ventana)

        def unidad5():
            self.ventana.iconify()
            self.u5=Unidad5(self.ventana)

        def unidad6():
            self.ventana.iconify()
            self.u6=Unidad6(self.ventana)
                            
                        
        self.boton1 = ttk.Button(self.ventana,text="PLAY", style="Redondo.TButton", command=game)
        self.boton1.place(x=760, y=347, width=100, height=40,)

        self.boton2 = ttk.Button(self.ventana,text="UNIDAD 1", style="Redondo.TButton",command=unidad1)
        self.boton2.place(x=90, y=160, width=200, height=60,)

        self.boton3 = ttk.Button(self.ventana,text="UNIDAD 2", style="Redondo.TButton",command=unidad2)
        self.boton3.place(x=90, y=260, width=200, height=60,)

        self.boton4 = ttk.Button(self.ventana,text="UNIDAD 3", style="Redondo.TButton", command=unidad3)
        self.boton4.place(x=90, y=360, width=200, height=60,)

        self.boton5 = ttk.Button(self.ventana,text="UNIDAD 4", style="Redondo.TButton",command=unidad4)
        self.boton5.place(x=90, y=460, width=200, height=60,)

        self.boton6 = ttk.Button(self.ventana,text="UNIDAD 5", style="Redondo.TButton",command=unidad5)
        self.boton6.place(x=90, y=560, width=200, height=60,)

        self.boton8 = ttk.Button(self.ventana,text="UNIDAD 6", style="Redondo.TButton",command=unidad6)
        self.boton8.place(x=90, y=660, width=200, height=60,)

        self.boton7 = ttk.Button(self.ventana,text="SALIR", style="Redondo.TButton",command=quit)
        self.boton7.place(x=580, y=680, width=100, height=40,)
        
        
        self.ventana.mainloop()

p=Principal()

