from tkinter import *
from tkinter import ttk
import tkinter as tk
from tkinter import messagebox
import os


class Unidad2:
    def __init__(self,ventana_principal):
        self.ventana = tk.Toplevel()
        self.ventana.title("ING  |  MIGUELROSALES")
        self.ventana.geometry("1200x797+380+130")
        self.ventana_principal = ventana_principal
        self.fondo = tk.PhotoImage(file=os.path.join(os.path.dirname(__file__), "unidades.gif"))
        self.img = Label(self.ventana,image=self.fondo)
        self.img.pack()

        self.ventana.resizable(False,False)
        
        self.boton0 = ttk.Button(self.ventana,text="REGRESAR", style="Redondo.TButton", command=self.regresar)
        self.boton0.place(x=500, y=680)

        self.boton1 = ttk.Button(self.ventana,text="ITERATIVOS", style="Redondo.TButton",command=self.iterativos)
        self.boton1.place(x=110, y=580, width=200, height=60,)
        self.boton1 = ttk.Button(self.ventana,text="OCULTAR", style="Redondo.TButton",command=self.destruiri)
        self.boton1.place(x=110, y=640, width=200, height=60,)


        self.boton2 = ttk.Button(self.ventana,text="RECURSIVOS", style="Redondo.TButton",command=self.recursivos)
        self.boton2.place(x=890, y=580, width=200, height=60,)
        self.boton2 = ttk.Button(self.ventana,text="OCULTAR", style="Redondo.TButton",command=self.destruir)
        self.boton2.place(x=890, y=640, width=200, height=60,)


    def regresar(self):
        self.ventana_principal.deiconify() 
        self.ventana.destroy()

    def iterativos(self): 
        self.boton3= ttk.Button(self.ventana, text="FACTORIAL", style="Redondo.TButton", command=self.factorial1)
        self.boton3.place(x=170, y=90, height=40)

        self.boton4= ttk.Button(self.ventana, text="FIBONACCI", style="Redondo.TButton", command=self.fibonacci1)
        self.boton4.place(x=170, y=170, height=40)

        self.boton5= ttk.Button(self.ventana, text="IZQUIERDA DERECHA", style="Redondo.TButton", command=self.izqder1)
        self.boton5.place(x=170, y=250, height=40)

        self.boton6= ttk.Button(self.ventana, text="DERECHA IZQUIERDA", style="Redondo.TButton", command=self.derizq1)
        self.boton6.place(x=170, y=300, height=40)

        self.boton7= ttk.Button(self.ventana, text="SUMA ARREGLO", style="Redondo.TButton", command=self.sumarre1)
        self.boton7.place(x=170, y=390, height=40)

        self.boton82= ttk.Button(self.ventana, text="EUCLIDES", style="Redondo.TButton", command=self.euclides1)
        self.boton82.place(x=170, y=440, height=40)

        self.boton8= ttk.Button(self.ventana, text="TORRES DE HANOI", style="Redondo.TButton", command=self.torrehanoi1)
        self.boton8.place(x=170, y=490, height=40)


    def recursivos(self): 
        self.boton31= ttk.Button(self.ventana, text="FACTORIAL", style="Redondo.TButton", command=self.factorial2)
        self.boton31.place(x=820, y=80, height=40)

        self.boton41= ttk.Button(self.ventana, text="FIBONACCI", style="Redondo.TButton", command=self.fibonacci2)
        self.boton41.place(x=820, y=130, height=40)

        self.boton51= ttk.Button(self.ventana, text="IZQUIERDA DERECHA", style="Redondo.TButton", command=self.izqder2)
        self.boton51.place(x=820, y=200, height=40)

        self.boton61= ttk.Button(self.ventana, text="DERECHA IZQUIERDA", style="Redondo.TButton", command=self.derizq2)
        self.boton61.place(x=820, y=270, height=40)

        self.boton71= ttk.Button(self.ventana, text="SUMA ARREGLO", style="Redondo.TButton", command=self.sumarre2)
        self.boton71.place(x=820, y=360, height=40)

        self.boton81= ttk.Button(self.ventana, text="EUCLIDES", style="Redondo.TButton", command=self.euclidesrec1)
        self.boton81.place(x=820, y=420, height=40)

        self.boton91= ttk.Button(self.ventana, text="TORRES DE HANOI", style="Redondo.TButton", command=self.torrehanoi2)
        self.boton91.place(x=820, y=480, height=40)
   
    def destruiri(self):
        self.boton3.destroy()
        self.boton4.destroy()
        self.boton5.destroy()
        self.boton6.destroy()
        self.boton7.destroy()
        self.boton8.destroy()
        self.boton82.destroy()
    def destruir(self):
        self.boton31.destroy()
        self.boton41.destroy()
        self.boton51.destroy()
        self.boton61.destroy()
        self.boton71.destroy()
        self.boton81.destroy()
        self.boton91.destroy()


    def factorial1(self):
        self.ventana_factorialitera = tk.Toplevel()
        self.ventana_factorialitera.title("MR | FACTORIAL ITERATIVO")
        self.ventana_factorialitera.geometry("850x478+580+190")

        self.fondo_facitera = tk.PhotoImage(file=os.path.join(os.path.dirname(__file__), "programas.gif"))
        self.img_factitera = tk.Label(self.ventana_factorialitera, image=self.fondo_facitera)
        self.img_factitera.pack()

        def regresar():
            self.ventana.deiconify()
            self.ventana_factorialitera.destroy()

        self.boton1 = ttk.Button(self.ventana_factorialitera, text="CERRAR", style="Redondo.TButton", command=regresar)
        self.boton1.place(x=325, y=380)

        self.boton2 = ttk.Button(self.ventana_factorialitera, text="CALCULAR", style="Redondo.TButton", command=self.calcular_fact)
        self.boton2.place(x=105, y=380)

        self.boton3 = ttk.Button(self.ventana_factorialitera, text="LIMPIAR", style="Redondo.TButton", command=self.limpiar2)
        self.boton3.place(x=555, y=380)

        self.msj1 = Label(self.ventana_factorialitera, text="INGRESA EL NUMERO: ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj1.place(x=200, y=55)
        self.entry1 = tk.Entry(self.ventana_factorialitera)
        self.entry1.place(x=200, y=100)
        
        self.msj2= Label(self.ventana_factorialitera, text="RESULTADO FACTORIAL: ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj2.place(x=560, y=140)
        self.entry6 = ttk.Entry(self.ventana_factorialitera)
        self.entry6.place(x=560, y=180)
        self.entry6.config(width=20)

    def calcular_fact(self):
        n = int(self.entry1.get())
        resultado = 1

        if n < 0:
            resultado 
        else:
            for i in range(2, n + 1):
                resultado *= i

        self.entry6.delete(0, tk.END)
        self.entry6.insert(0, resultado)

    def limpiar21(self):
        self.entry1.delete(0, tk.END)
        self.entry6.delete(0, tk.END)




    def fibonacci1(self):
        self.ventana_fiboitera = tk.Toplevel()
        self.ventana_fiboitera.title("MR | FIBONACCI ITERATIVO")
        self.ventana_fiboitera.geometry("850x478+580+190")

        self.fondo_fiboiter= tk.PhotoImage(file=os.path.join(os.path.dirname(__file__), "programas.gif"))
        self.img_fiboitera = tk.Label(self.ventana_fiboitera, image=self.fondo_fiboiter)
        self.img_fiboitera.pack()

        def regresar():
            self.ventana.deiconify()
            self.ventana_fiboitera.destroy()

        self.boton1 = ttk.Button(self.ventana_fiboitera, text="CERRAR", style="Redondo.TButton", command=regresar)
        self.boton1.place(x=325, y=380)

        self.boton2 = ttk.Button(self.ventana_fiboitera, text="CALCULAR", style="Redondo.TButton", command=self.calcular_fibo)
        self.boton2.place(x=105, y=380)

        self.boton3 = ttk.Button(self.ventana_fiboitera, text="LIMPIAR", style="Redondo.TButton", command=self.limpiar22)
        self.boton3.place(x=555, y=380)

        self.msj1 = Label(self.ventana_fiboitera, text="INGRESA EL NUMERO: ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj1.place(x=200, y=55)
        self.entry1 = tk.Entry(self.ventana_fiboitera)
        self.entry1.place(x=200, y=100)
        
        self.msj2= Label(self.ventana_fiboitera, text="RESULTADO FIBONACCI: ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj2.place(x=560, y=140)
        self.entry6 = ttk.Entry(self.ventana_fiboitera)
        self.entry6.place(x=560, y=180)
        self.entry6.config(width=20)

    def calcular_fibo(self):
        n = int(self.entry3.get())

        if n < 0:
            resultado = "Ingrese un número positivo"
        elif n == 0:
            resultado = []
        elif n == 1:
            resultado = [0]
        else:
            a, b = 0, 1
            i = 2
            resultado = [0, 1]
            while i < n:
                a, b = b, a + b
                resultado.append(b)
                i += 1

        self.entry6.delete(0, tk.END)
        self.entry6.insert(0, resultado)

    def limpiar22(self):
        self.entry1.delete(0, tk.END)
        self.entry6.delete(0, tk.END)









































    def izqder1(self):
        self.ventana_izqder1 = tk.Toplevel()
        self.ventana_izqder1.title("MR | ARREGLO IZQDER ITERATIVO")
        self.ventana_izqder1.geometry("850x478+580+190")

        self.fondo_izqdere1 = tk.PhotoImage(file=os.path.join(os.path.dirname(__file__), "programas.gif"))
        self.img_izqder1= tk.Label(self.ventana_izqder1, image=self.fondo_izqdere1)
        self.img_izqder1.pack()

        def regresar():
            self.ventana.deiconify()
            self.ventana_izqder1.destroy()

        self.boton1 = ttk.Button(self.ventana_izqder1, text="CERRAR", style="Redondo.TButton", command=regresar)
        self.boton1.place(x=325, y=380)

        self.boton2 = ttk.Button(self.ventana_izqder1, text="CALCULAR", style="Redondo.TButton", command=self.calcular_izqdere)
        self.boton2.place(x=105, y=380)

        self.boton3 = ttk.Button(self.ventana_izqder1, text="LIMPIAR", style="Redondo.TButton", command=self.limpiar23)
        self.boton3.place(x=555, y=380)

        self.msj1 = tk.Label(self.ventana_izqder1, text="INGRESA EL NUMERO: ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj1.place(x=200, y=155)
        self.entry1 = tk.Entry(self.ventana_izqder1)
        self.entry1.place(x=200, y=200)
        self.entry1.config(state="disabled")  

        self.msj3 = tk.Label(self.ventana_izqder1, text="INGRESA EL TAMAÑO DEL ARREGLO: ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj3.place(x=200, y=55)
        self.entry3 = tk.Entry(self.ventana_izqder1)
        self.entry3.place(x=200, y=100)
        self.boton5 = ttk.Button(self.ventana_izqder1, text="ACEPTAR", style="Redondo.TButton", command=self.aceptar)
        self.boton5.place(x=105, y=250)
        
        self.msj2 = tk.Label(self.ventana_izqder1, text="RESULTADO IZQUIERDA-DERECHA: ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj2.place(x=560, y=200)
        self.entry61 = ttk.Entry(self.ventana_izqder1)
        self.entry61.place(x=560, y=240)
        self.entry61.config(width=20)

    def aceptar(self):
        tamano = int(self.entry3.get())
        self.arreglo = [0] * tamano
        self.msj1.config(text="INGRESA LOS DATOS DEL ARREGLO (separados por espacio): ")
        self.entry1.config(state="normal")
        self.boton5.config(state="disabled")

    def calcular_izqdere(self):
        if hasattr(self, 'arreglo'):
            datos = self.entry1.get()
            datos_lista = datos.split(" ")

            if len(datos_lista) == len(self.arreglo):
                self.arreglo = datos_lista
                self.arreglo.sort()

                self.entry61.delete(0, tk.END)
                self.entry61.insert(0, " ".join(map(str, self.arreglo)))
            else:
                self.entry61.delete(0, tk.END)
                self.entry61.insert(0, "ERROR")
        else:
            self.entry61.delete(0, tk.END)
            self.entry61.insert(0, "ERROR")

    def limpiar23(self):
        if hasattr(self, 'arreglo'):
            self.entry1.delete(0, tk.END)
            self.entry61.delete(0, tk.END)















    def derizq1(self):
        self.ventana_derizq1 = tk.Toplevel()
        self.ventana_derizq1.title("MR | ARRELO DERIZQ ITERATIVO")
        self.ventana_derizq1.geometry("850x478+580+190")

        self.fondo_dereizq1= tk.PhotoImage(file=os.path.join(os.path.dirname(__file__), "programas.gif"))
        self.img_derizq1 = tk.Label(self.ventana_derizq1, image=self.fondo_dereizq1)
        self.img_derizq1.pack()

        def regresar():
            self.ventana.deiconify()
            self.ventana_derizq1.destroy()

        self.boton1 = ttk.Button(self.ventana_derizq1, text="CERRAR", style="Redondo.TButton", command=regresar)
        self.boton1.place(x=325, y=380)

        self.boton2 = ttk.Button(self.ventana_derizq1, text="CALCULAR", style="Redondo.TButton", command=self.calcular_dereizq1)
        self.boton2.place(x=105, y=380)

        self.boton3 = ttk.Button(self.ventana_derizq1, text="LIMPIAR", style="Redondo.TButton", command=self.limpiar24)
        self.boton3.place(x=555, y=380)

        self.msj1 = tk.Label(self.ventana_derizq1, text="INGRESA EL NUMERO: ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj1.place(x=200, y=155)
        self.entry1 = tk.Entry(self.ventana_derizq1)
        self.entry1.place(x=200, y=200)
        self.entry1.config(state="disabled")  

        self.msj3 = tk.Label(self.ventana_derizq1, text="INGRESA EL TAMAÑO DEL ARREGLO: ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj3.place(x=200, y=55)
        self.entry3 = tk.Entry(self.ventana_derizq1)
        self.entry3.place(x=200, y=100)
        self.boton5 = ttk.Button(self.ventana_derizq1, text="ACEPTAR", style="Redondo.TButton", command=self.aceptar1)
        self.boton5.place(x=105, y=250)
        
        self.msj2= Label(self.ventana_derizq1, text="RESULTADO DERECHA-IZQUIERDA: ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj2.place(x=560, y=200)
        self.entry62 = ttk.Entry(self.ventana_derizq1)
        self.entry62.place(x=560, y=240)
        self.entry62.config(width=20)

    def aceptar1(self):
        tamano = int(self.entry3.get())
        self.tamano = tamano
        self.arreglo = [0] * tamano
        self.msj1.config(text="INGRESA LOS DATOS DEL ARREGLO (separados por espacio): ")
        self.entry1.config(state="normal")
        self.boton5.config(state="disabled")

    def calcular_dereizq1(self):
        if hasattr(self, 'arreglo'):
            datos = self.entry1.get()
            datos_lista = datos.split(" ")

            if len(datos_lista) == self.tamano:
                datos_lista = datos_lista[::-1]

                self.entry62.delete(0, tk.END)
                self.entry62.insert(0, " ".join(map(str, datos_lista)))
            else:
                self.entry62.delete(0, tk.END)
                self.entry62.insert(0, "ERROR:datos")
        else:
            self.entry62.delete(0, tk.END)
            self.entry62.insert(0, "ERROR:datos")

    def limpiar24(self):
        if hasattr(self, 'arreglo'):
            self.entry1.delete(0, tk.END)
        self.entry62.delete(0, tk.END)














































    def sumarre1(self):
        self.ventana_sumarre1 = tk.Toplevel()
        self.ventana_sumarre1.title("MR | SUMA ARREGLO ITERATIVO")
        self.ventana_sumarre1.geometry("850x478+580+190")

        self.fondo_sumarreg1 = tk.PhotoImage(file=os.path.join(os.path.dirname(__file__), "programas.gif"))
        self.img_sumarre1 = tk.Label(self.ventana_sumarre1, image=self.fondo_sumarreg1)
        self.img_sumarre1.pack()

        def regresar():
            self.ventana.deiconify()
            self.ventana_sumarre1.destroy()

        self.boton1 = ttk.Button(self.ventana_sumarre1, text="CERRAR", style="Redondo.TButton", command=regresar)
        self.boton1.place(x=325, y=380)

        self.boton2 = ttk.Button(self.ventana_sumarre1, text="CALCULAR", style="Redondo.TButton", command=self.calcular_sumaarre)
        self.boton2.place(x=105, y=380)

        self.boton3 = ttk.Button(self.ventana_sumarre1, text="LIMPIAR", style="Redondo.TButton", command=self.limpiar25)
        self.boton3.place(x=555, y=380)

        self.msj1 = tk.Label(self.ventana_sumarre1, text="INGRESA EL NUMERO: ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj1.place(x=200, y=155)
        self.entry1 = tk.Entry(self.ventana_sumarre1)
        self.entry1.place(x=200, y=200)
        self.entry1.config(state="disabled")  

        self.msj3 = tk.Label(self.ventana_sumarre1, text="INGRESA EL TAMAÑO DEL ARREGLO: ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj3.place(x=200, y=55)
        self.entry3 = tk.Entry(self.ventana_sumarre1)
        self.entry3.place(x=200, y=100)
        self.boton5 = ttk.Button(self.ventana_sumarre1, text="ACEPTAR", style="Redondo.TButton", command=self.aceptar)
        self.boton5.place(x=105, y=250)
        
        self.msj2= Label(self.ventana_sumarre1, text="RESULTADO SUMA ARREGLO: ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj2.place(x=560, y=200)
        self.entry6 = ttk.Entry(self.ventana_sumarre1)
        self.entry6.place(x=560, y=240)
        self.entry6.config(width=20)

    def aceptar(self):
        tamano = int(self.entry3.get())
        self.arreglo = [0] * tamano
        self.msj1.config(text="INGRESA LOS DATOS DEL ARREGLO (separados por espacio): ")
        self.entry1.config(state="normal")
        self.boton5.config(state="disabled")
        
    def calcular_sumaarre(self):
        if hasattr(self, 'arreglo'):
            numeros = self.entry1.get()
            numeros_lista = numeros.split(" ")
            numeros_enteros = [float(num) for num in numeros_lista]

            tamano_arreglo = int(self.entry3.get())

            if tamano_arreglo <= len(numeros_enteros):
                suma = 0
                for i in range(tamano_arreglo):
                    suma += numeros_enteros[i]
            else:
                suma = "ERROR: De Tamaño"

            self.entry6.delete(0, tk.END)
            self.entry6.insert(0, suma)
        else:
            self.entry6.delete(0, tk.END)
            self.entry6.insert(0, "ERROR")
        
    def limpiar25(self):
        if hasattr(self, 'arreglo'):
            self.entry1.delete(0, tk.END)
        self.entry6.delete(0, tk.END)

















    def torrehanoi1(self):
        self.ventana_torreshanoi = tk.Toplevel()
        self.ventana_torreshanoi.title("MR | TORRES HANOI ITERATIVO")
        self.ventana_torreshanoi.geometry("850x478+580+190")

        self.fondo_torreshanoi = tk.PhotoImage(file=os.path.join(os.path.dirname(__file__), "programas.gif"))
        self.img_torreshanoi = tk.Label(self.ventana_torreshanoi, image=self.fondo_torreshanoi)
        self.img_torreshanoi.pack()

        def regresar():
            self.ventana.deiconify()
            self.ventana_torreshanoi.destroy()
        
        
        self.boton1 = ttk.Button(self.ventana_torreshanoi, text="CERRAR", style="Redondo.TButton", command=regresar)
        self.boton1.place(x=325, y=380)

        self.boton2 = ttk.Button(self.ventana_torreshanoi, text="CALCULAR", style="Redondo.TButton", command=self.calcular_torreshanoi)
        self.boton2.place(x=105, y=380)

        self.boton3 = ttk.Button(self.ventana_torreshanoi, text="LIMPIAR", style="Redondo.TButton", command=self.limpiar26)
        self.boton3.place(x=555, y=380)

        self.msj1 = tk.Label(self.ventana_torreshanoi, text="INGRESA EL NUMERO DE DISCOS: ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj1.place(x=200, y=55)
        self.entry1 = tk.Entry(self.ventana_torreshanoi)
        self.entry1.place(x=200, y=100)

        self.msj2 = tk.Label(self.ventana_torreshanoi, text="PASOS PARA RESOLVER: ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj2.place(x=560, y=105)
        self.texto_procedimiento = tk.Text(self.ventana_torreshanoi, width=70, height=15) 
        self.texto_procedimiento.place(x=240, y=130)
    
        

    def calcular_torreshanoi(self):
        num_discos = int(self.entry1.get())
        self.texto_procedimiento.delete(1.0, tk.END) 
        pasos = self.torres_hanoi_iterativo(num_discos, 'Torre A', 'Torre B', 'Torre C')
        self.texto_procedimiento.insert(tk.END, pasos)

    def torres_hanoi_iterativo(self, n, origen, auxiliar, destino):
        if n <= 0:
            return "El numero de discos debe ser mayor que cero"
        if n % 2 == 0:
            auxiliar, destino = destino, auxiliar
        num_movimientos = 2 ** n - 1
        pasos = []
        for i in range(1, num_movimientos + 1):
            if i % 3 == 1:
                pasos.append(f'Mover disco desde {origen} hasta {destino}')
            elif i % 3 == 2:
                pasos.append(f'Mover disco desde {origen} hasta {auxiliar}')
            else:
                pasos.append(f'Mover disco desde {auxiliar} hasta {destino}')
        return "\n".join(pasos)


    def limpiar26(self):
        self.entry1.delete(0, tk.END)
        self.texto_procedimiento.delete(1.0, tk.END)



    def euclides1(self):
        self.ventana_euclides = tk.Toplevel()
        self.ventana_euclides.title("MR | EUCLIDES ITERATIVO")
        self.ventana_euclides.geometry("850x478+580+190")

        self.fondo_euclides = tk.PhotoImage(file=os.path.join(os.path.dirname(__file__), "programas.gif"))
        self.img_euclides = tk.Label(self.ventana_euclides, image=self.fondo_euclides)
        self.img_euclides.pack()

        def regresar():
            self.ventana.deiconify()
            self.ventana_euclides.destroy()

        self.boton1 = ttk.Button(self.ventana_euclides, text="CERRAR", style="Redondo.TButton", command=regresar)
        self.boton1.place(x=325, y=380)

        self.boton2 = ttk.Button(self.ventana_euclides, text="CALCULAR", style="Redondo.TButton", command=self.calcular_euclides)
        self.boton2.place(x=105, y=380)

        self.boton3 = ttk.Button(self.ventana_euclides, text="LIMPIAR", style="Redondo.TButton", command=self.limpiareu)
        self.boton3.place(x=555, y=380)

        self.msj3 = tk.Label(self.ventana_euclides, text=" ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj3.place(x=405, y=180)

        self.msj1 = Label(self.ventana_euclides, text="INGRESA EL NUMERO 1 EUCLIDES: ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj1.place(x=200, y=55)
        self.entry1 = tk.Entry(self.ventana_euclides)
        self.entry1.place(x=200, y=100)

        self.msj11 = Label(self.ventana_euclides, text="INGRESA EL NUMERO 2 EUCLIDES: ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj11.place(x=200, y=125)
        self.entry11 = tk.Entry(self.ventana_euclides)
        self.entry11.place(x=200, y=170)
        


    def calcular_euclides(self):
        numero1 = int(self.entry1.get())
        numero2 = int(self.entry11.get())
        a = numero1
        b = numero2
        while b != 0:
            a, b = b, a % b

        resultado = a
        self.msj3.config(text=f"El MCD es: {resultado}")

    def limpiareu(self):
        self.entry1.delete(0, tk.END)
        self.entry11.delete(0, tk.END)




############################################################
############################################################
############################################################
############################################################
############################################################
############################################################
############################################################
############################################################
############################################################
































    def factorial2(self):
        self.ventana_factorialrec = tk.Toplevel()
        self.ventana_factorialrec.title("MR | FACTORIAL RECURSIVO")
        self.ventana_factorialrec.geometry("850x478+580+190")

        self.fondo_factorialrec = tk.PhotoImage(file=os.path.join(os.path.dirname(__file__), "programas.gif"))
        self.img_factorialrec = tk.Label(self.ventana_factorialrec, image=self.fondo_factorialrec)
        self.img_factorialrec.pack()

        def regresar():
            self.ventana.deiconify()
            self.ventana_factorialrec.destroy()

        self.boton1 = ttk.Button(self.ventana_factorialrec, text="CERRAR", style="Redondo.TButton", command=regresar)
        self.boton1.place(x=325, y=380)

        self.boton2 = ttk.Button(self.ventana_factorialrec, text="CALCULAR", style="Redondo.TButton", command=self.calcular_fact)
        self.boton2.place(x=105, y=380)

        self.boton3 = ttk.Button(self.ventana_factorialrec, text="LIMPIAR", style="Redondo.TButton", command=self.limpiar2)
        self.boton3.place(x=555, y=380)

        self.msj1 = Label(self.ventana_factorialrec, text="INGRESA EL NUMERO: ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj1.place(x=200, y=55)
        self.entry1 = tk.Entry(self.ventana_factorialrec)
        self.entry1.place(x=200, y=100)
        
        self.msj2= Label(self.ventana_factorialrec, text="RESULTADO FACTORIAL: ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj2.place(x=560, y=140)
        self.entry6 = ttk.Entry(self.ventana_factorialrec)
        self.entry6.place(x=560, y=180)
        self.entry6.config(width=20)

    def calcular_fact(self):
        n = int(self.entry1.get()) 
        self.resultado = self.factorial_rec(n)

        self.entry6.delete(0, tk.END)
        self.entry6.insert(0, int(self.resultado))

    def factorial_rec(self, n):
        if n == 0:
            return 1
        else:
            return n * self.factorial_rec(n - 1)

    def limpiar2(self):
        self.entry1.delete(0, tk.END)
        self.entry6.delete(0, tk.END)


    def fibonacci2(self):
        self.ventana_fiborecu= tk.Toplevel()
        self.ventana_fiborecu.title("MR | FIBONACCI RECURSIVO")
        self.ventana_fiborecu.geometry("850x478+580+190")

        self.fondo_fiborecu = tk.PhotoImage(file=os.path.join(os.path.dirname(__file__), "programas.gif"))
        self.img_fiborecu= tk.Label(self.ventana_fiborecu, image=self.fondo_fiborecu)
        self.img_fiborecu.pack()

        def regresar():
            self.ventana.deiconify()
            self.ventana_fiborecu.destroy()

        self.boton1 = ttk.Button(self.ventana_fiborecu, text="CERRAR", style="Redondo.TButton", command=regresar)
        self.boton1.place(x=325, y=380)

        self.boton2 = ttk.Button(self.ventana_fiborecu, text="CALCULAR", style="Redondo.TButton", command=self.calcular_fibo)
        self.boton2.place(x=105, y=380)

        self.boton3 = ttk.Button(self.ventana_fiborecu, text="LIMPIAR", style="Redondo.TButton", command=self.limpiar3)
        self.boton3.place(x=555, y=380)

        self.msj1 = Label(self.ventana_fiborecu, text="INGRESA EL NUMERO: ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj1.place(x=200, y=55)
        self.entry1 = tk.Entry(self.ventana_fiborecu)
        self.entry1.place(x=200, y=100)
        
        self.msj2= Label(self.ventana_fiborecu, text="RESULTADO FIBONACCI: ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj2.place(x=560, y=140)
        self.entry6 = ttk.Entry(self.ventana_fiborecu)
        self.entry6.place(x=560, y=180)
        self.entry6.config(width=20)

    def calcular_fibo(self):
        n = int(self.entry1.get())
        resultado = self.fibonacci_rec(n)
        self.entry6.delete(0, tk.END)
        self.entry6.insert(0, resultado) 

    def fibonacci_rec(self, n):
        if n == 0:
            return 0
        elif n == 1:
            return 1
        else:
            return self.fibonacci_rec(n-1) + self.fibonacci_rec(n-2)

    def limpiar3(self):
        self.entry1.delete(0, tk.END)
        self.entry6.delete(0, tk.END)













































    def izqder2(self):
        self.ventana_izqderrec= tk.Toplevel()
        self.ventana_izqderrec.title("MR | ARREGLO IZQDER RECURSIVO")
        self.ventana_izqderrec.geometry("850x478+580+190")

        self.fondo_izqderrec= tk.PhotoImage(file=os.path.join(os.path.dirname(__file__), "programas.gif"))
        self.img_izqderrec= tk.Label(self.ventana_izqderrec, image=self.fondo_izqderrec)
        self.img_izqderrec.pack()

        def regresar():
            self.ventana.deiconify()
            self.ventana_izqderrec.destroy()

        self.boton1 = ttk.Button(self.ventana_izqderrec, text="CERRAR", style="Redondo.TButton", command=regresar)
        self.boton1.place(x=325, y=380)
        self.boton2 = ttk.Button(self.ventana_izqderrec, text="CALCULAR", style="Redondo.TButton", command=self.calcular_izqdere2)
        self.boton2.place(x=105, y=380)

        self.boton3 = ttk.Button(self.ventana_izqderrec, text="LIMPIAR", style="Redondo.TButton", command=self.limpiar4)
        self.boton3.place(x=555, y=380)

        self.msj1 = tk.Label(self.ventana_izqderrec, text="INGRESA EL NUMERO: ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj1.place(x=200, y=155)
        self.entry1 = tk.Entry(self.ventana_izqderrec)
        self.entry1.place(x=200, y=200)
        self.entry1.config(state="disabled")  

        self.msj3 = tk.Label(self.ventana_izqderrec, text="INGRESA EL TAMAÑO DEL ARREGLO: ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj3.place(x=200, y=55)
        self.entry3 = tk.Entry(self.ventana_izqderrec)
        self.entry3.place(x=200, y=100)
        self.boton5 = ttk.Button(self.ventana_izqderrec, text="ACEPTAR", style="Redondo.TButton", command=self.aceptar)
        self.boton5.place(x=105, y=250)
        
        self.msj2= Label(self.ventana_izqderrec, text="RESULTADO IZQUIERDA-DERECHA: ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj2.place(x=560, y=200)
        self.entry6 = ttk.Entry(self.ventana_izqderrec)
        self.entry6.place(x=560, y=240)
        self.entry6.config(width=20)

    def aceptar(self):
        self.tamano = int(self.entry3.get())
        self.arreglo = [0] * self.tamano
        self.msj1.config(text="INGRESA LOS DATOS DEL ARREGLO (separados por espacio): ")
        self.entry1.config(state="normal")
        self.boton5.config(state="disabled")

    def calcular_izqdere2(self):
        if hasattr(self, 'arreglo'):
            datos = self.entry1.get()
            datos_lista = datos.split(" ")

            if len(datos_lista) == len(self.arreglo):
                self.arreglo = datos_lista

                resultado = self.izqdere_recursivo(self.arreglo, 0, len(self.arreglo) - 1)

                self.entry6.delete(0, tk.END)
                self.entry6.insert(0, resultado)
            else:
                self.entry6.delete(0, tk.END)
                self.entry6.insert(0, "ERROR Datos")
        else:
            self.entry6.delete(0, tk.END)
            self.entry6.insert(0, "ERROR Daots")

    def izqdere_recursivo(self, arreglo, inicio, fin):
        if inicio == fin:
            return arreglo[inicio]
        else:
            medio = (inicio + fin) // 2
            izquierda = self.izqdere_recursivo(arreglo, inicio, medio)
            derecha = self.izqdere_recursivo(arreglo, medio + 1, fin)
            return f"{izquierda} {derecha}"

    def limpiar4(self):
        self.entry1.delete(0, tk.END)
        self.entry6.delete(0, tk.END)





    def derizq2(self):
        self.ventana_derizqrec = tk.Toplevel()
        self.ventana_derizqrec.title("MR | ARRELO DERIZQ RECURSIVO")
        self.ventana_derizqrec.geometry("850x478+580+190")

        self.fondo_derizqrec= tk.PhotoImage(file=os.path.join(os.path.dirname(__file__), "programas.gif"))
        self.img_derizqrec= tk.Label(self.ventana_derizqrec, image=self.fondo_derizqrec)
        self.img_derizqrec.pack()

        def regresar():
            self.ventana.deiconify()
            self.ventana_derizqrec.destroy()

        self.boton1 = ttk.Button(self.ventana_derizqrec, text="CERRAR", style="Redondo.TButton", command=regresar)
        self.boton1.place(x=325, y=380)
        self.boton2 = ttk.Button(self.ventana_derizqrec, text="CALCULAR", style="Redondo.TButton", command=self.calcular_arre)
        self.boton2.place(x=105, y=380)

        self.boton3 = ttk.Button(self.ventana_derizqrec, text="LIMPIAR", style="Redondo.TButton", command=self.limpiar5)
        self.boton3.place(x=555, y=380)

        self.msj1 = tk.Label(self.ventana_derizqrec, text="INGRESA EL NUMERO: ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj1.place(x=200, y=155)
        self.entry1 = tk.Entry(self.ventana_derizqrec)
        self.entry1.place(x=200, y=200)
        self.entry1.config(state="disabled")  

        self.msj3 = tk.Label(self.ventana_derizqrec, text="INGRESA EL TAMAÑO DEL ARREGLO: ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj3.place(x=200, y=55)
        self.entry3 = tk.Entry(self.ventana_derizqrec)
        self.entry3.place(x=200, y=100)
        self.boton5 = ttk.Button(self.ventana_derizqrec, text="ACEPTAR", style="Redondo.TButton", command=self.aceptar)
        self.boton5.place(x=105, y=250)
        
        self.msj2= Label(self.ventana_derizqrec, text="RESULTADO DERECHA-IZQUIERDA: ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj2.place(x=560, y=200)
        self.entry6 = ttk.Entry(self.ventana_derizqrec)
        self.entry6.place(x=560, y=240)
        self.entry6.config(width=20)

    def aceptar(self):
        self.tamano = int(self.entry3.get())
        self.arreglo = [0] * self.tamano
        self.msj1.config(text="INGRESA LOS DATOS DEL ARREGLO (separados por espacio): ")
        self.entry1.config(state="normal")
        self.boton5.config(state="disabled")

    def calcular_arre(self):
        numeros = self.entry1.get()
        nums = numeros.split(" ")
        x = [int(num) for num in nums]

        if len(x) == self.tamano:
            self.entry6.delete(0, tk.END)
            resultado = self.arregloderrec(x)
            self.entry6.insert(0, resultado)
        else:
            self.entry6.delete(0, tk.END)
            self.entry6.insert(0, "ERROR Datos")

    def arregloderrec(self, lista):
        if not lista:
            return []
        else:
            return self.arregloderrec(lista[1:]) + [lista[0]]


    def limpiar5(self):
        self.entry1.delete(0, tk.END)
        self.entry6.delete(0, tk.END)





























































    def sumarre2(self):
        self.ventana_sumarrerec= tk.Toplevel()
        self.ventana_sumarrerec.title("MR | SUMA ARREGLO RECURSIVO")
        self.ventana_sumarrerec.geometry("850x478+580+190")

        self.fondo_sumarrerec= tk.PhotoImage(file=os.path.join(os.path.dirname(__file__), "programas.gif"))
        self.img_sumarrerec= tk.Label(self.ventana_sumarrerec, image=self.fondo_sumarrerec)
        self.img_sumarrerec.pack()

        def regresar():
            self.ventana.deiconify()
            self.ventana_sumarrerec.destroy()

        self.boton1 = ttk.Button(self.ventana_sumarrerec, text="CERRAR", style="Redondo.TButton", command=regresar)
        self.boton1.place(x=325, y=380)
        self.boton2 = ttk.Button(self.ventana_sumarrerec, text="CALCULAR", style="Redondo.TButton", command=self.calcular_suma)
        self.boton2.place(x=105, y=380)

        self.boton3 = ttk.Button(self.ventana_sumarrerec, text="LIMPIAR", style="Redondo.TButton", command=self.limpiar6)
        self.boton3.place(x=555, y=380)

        self.msj1 = tk.Label(self.ventana_sumarrerec, text="INGRESA EL NUMERO: ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj1.place(x=200, y=155)
        self.entry1 = tk.Entry(self.ventana_sumarrerec)
        self.entry1.place(x=200, y=200)
        self.entry1.config(state="disabled")  

        self.msj3 = tk.Label(self.ventana_sumarrerec, text="INGRESA EL TAMAÑO DEL ARREGLO: ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj3.place(x=200, y=55)
        self.entry3 = tk.Entry(self.ventana_sumarrerec)
        self.entry3.place(x=200, y=100)
        self.boton5 = ttk.Button(self.ventana_sumarrerec, text="ACEPTAR", style="Redondo.TButton", command=self.aceptar)
        self.boton5.place(x=105, y=250)
        
        self.msj2= Label(self.ventana_sumarrerec, text="RESULTADO SUMA ARREGLO: ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj2.place(x=560, y=200)
        self.entry6 = ttk.Entry(self.ventana_sumarrerec)
        self.entry6.place(x=560, y=240)
        self.entry6.config(width=20)

    def aceptar(self):
        self.tamano = int(self.entry3.get())
        self.arreglo = [0] * self.tamano
        self.msj1.config(text="INGRESA LOS DATOS DEL ARREGLO (separados por espacio): ")
        self.entry1.config(state="normal")
        self.boton5.config(state="disabled")

    def calcular_sumaarre_recursiva(self, numeros_lista, tamano_arreglo, indice):
        if indice >= tamano_arreglo:
            return 0
        else:
            return numeros_lista[indice] + self.calcular_sumaarre_recursiva(numeros_lista, tamano_arreglo, indice + 1)

    def calcular_suma(self):
        if hasattr(self, 'arreglo'):
            numeros = self.entry1.get()
            numeros_lista = numeros.split(" ")
            numeros_enteros = [float(num) for num in numeros_lista]

            if len(numeros_enteros) == int(self.entry3.get()):
                suma = self.calcular_sumaarre_recursiva(numeros_enteros, len(numeros_enteros), 0)
            else:
                suma = "ERROR: Tamaño"

            self.entry6.delete(0, tk.END)
            self.entry6.insert(0, suma)
        else:
            self.entry6.delete(0, tk.END)
            self.entry6.insert(0, "ERROR")


    def limpiar6(self):
        self.entry1.delete(0, tk.END)
        self.entry6.delete(0, tk.END)
    







    def euclidesrec1(self):
        self.ventana_euclidesrec = tk.Toplevel()
        self.ventana_euclidesrec.title("MR | EUCLIDES RECURSIVO")
        self.ventana_euclidesrec.geometry("850x478+580+190")

        self.fondo_euclidesr = tk.PhotoImage(file=os.path.join(os.path.dirname(__file__), "programas.gif"))
        self.img_euclidesrec = tk.Label(self.ventana_euclidesrec, image=self.fondo_euclidesr)
        self.img_euclidesrec.pack()

        def regresar():
            self.ventana.deiconify()
            self.ventana_euclidesrec.destroy()

        self.boton1 = ttk.Button(self.ventana_euclidesrec, text="CERRAR", style="Redondo.TButton", command=regresar)
        self.boton1.place(x=325, y=380)

        self.boton2 = ttk.Button(self.ventana_euclidesrec, text="CALCULAR", style="Redondo.TButton", command=self.calcular_euclidesrec)
        self.boton2.place(x=105, y=380)

        self.boton3 = ttk.Button(self.ventana_euclidesrec, text="LIMPIAR", style="Redondo.TButton", command=self.limpiarecu)
        self.boton3.place(x=555, y=380)

        self.msj3 = tk.Label(self.ventana_euclidesrec, text=" ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj3.place(x=405, y=180)

        self.msj1 = Label(self.ventana_euclidesrec, text="INGRESA EL NUMERO 1 EUCLIDES: ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj1.place(x=200, y=55)
        self.entry9 = tk.Entry(self.ventana_euclidesrec)
        self.entry9.place(x=200, y=100)

        self.msj11 = Label(self.ventana_euclidesrec, text="INGRESA EL NUMERO 2 EUCLIDES: ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj11.place(x=200, y=125)
        self.entry41 = tk.Entry(self.ventana_euclidesrec)
        self.entry41.place(x=200, y=170)
        

    def calcular_euclidesrec(self):
        numero1 = int(self.entry9.get())
        numero2 = int(self.entry41.get())
        
        resultado = self.euclides_recursivo(numero1, numero2)
        self.msj3.config(text=f"El MCD es: {resultado}")

    def euclides_recursivo(self, a, b):
        if b == 0:
            return a
        else:
            return self.euclides_recursivo(b, a % b)

    def limpiarecu(self):
        self.entry9.delete(0, tk.END)
        self.entry41.delete(0, tk.END)




    def torrehanoi2(self):

        self.ventana_torresrec=tk.Toplevel()
        self.ventana_torresrec.title("MR | TORRES HANOI RECURSIVO")
        self.ventana_torresrec.geometry("850x478+580+190")

        self.fondo_torresrec = tk.PhotoImage(file=os.path.join(os.path.dirname(__file__), "programas.gif"))
        self.img_torresrec = tk.Label(self.ventana_torresrec, image=self.fondo_torresrec)
        self.img_torresrec.pack()

        def regresar():
            self.ventana.deiconify()
            self.ventana_torresrec.destroy()

        self.boton1 = ttk.Button(self.ventana_torresrec, text="CERRAR", style="Redondo.TButton", command=regresar)
        self.boton1.place(x=325, y=380)

        self.boton2 = ttk.Button(self.ventana_torresrec, text="CALCULAR", style="Redondo.TButton", command=self.calcular_torreshanoi3)
        self.boton2.place(x=105, y=380)

        self.boton3 = ttk.Button(self.ventana_torresrec, text="LIMPIAR", style="Redondo.TButton", command=self.limpiarto)
        self.boton3.place(x=555, y=380)

        self.msj1 = tk.Label(self.ventana_torresrec, text="INGRESA EL NUMERO DE DISCOS: ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj1.place(x=200, y=55)
        self.entry1 = tk.Entry(self.ventana_torresrec)
        self.entry1.place(x=200, y=100)

        self.msj2 = tk.Label(self.ventana_torresrec, text="PASOS PARA RESOLVER: ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj2.place(x=560, y=105)
        self.texto_procedimiento = tk.Text(self.ventana_torresrec, width=70, height=15) 
        self.texto_procedimiento.place(x=240, y=130)
    def calcular_torreshanoi3(self):
        num_discos = int(self.entry1.get())
        self.texto_procedimiento.delete(1.0, tk.END) 
        pasos = self.torres_hanoi_iterativo(num_discos, 'Torre A', 'Torre B', 'Torre C')
        self.texto_procedimiento.insert(tk.END, pasos)

    def torres_hanoi_recursivo(self, n, origen, auxiliar, destino):
        if n <= 0:
            return "El número de discos debe ser mayor que cero."
        if n == 1:
            return f'Mover disco desde {origen} hasta {destino}'
        
        paso1 = self.torres_hanoi_recursivo(n - 1, origen, destino, auxiliar)
        paso2 = f'Mover disco desde {origen} hasta {destino}'
        paso3 = self.torres_hanoi_recursivo(n - 1, auxiliar, origen, destino)

        return paso1 + "\n" + paso2 + "\n" + paso3

    
    def limpiarto(self):
        self.entry1.delete(0, tk.END)
        self.texto_procedimiento.delete(1.0, tk.END)