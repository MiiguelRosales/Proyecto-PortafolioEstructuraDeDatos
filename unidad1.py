from tkinter import *
from tkinter import ttk
import tkinter as tk
from tkinter import messagebox
from numpy import *
import os

class Unidad1:
    def __init__(self,ventana_principal):
        self.calificaciones_1= [] 
        self.calificaciones_2= [] 
        self.ventana_principal= ventana_principal

        self.ventana= tk.Toplevel()
        self.ventana.title("ING | MIGUELROSALES")
        self.ventana.geometry("1200x797+380+130")

        self.fondo= tk.PhotoImage(file=os.path.join(os.path.dirname(__file__), "unidades.gif"))
        self.img= Label(self.ventana, image=self.fondo)
        self.img.pack()

        self.ventana.resizable(False, False)

        def regresar():
            self.ventana_principal.deiconify()
            self.ventana.destroy()

        self.boton1= ttk.Button(self.ventana, text="REGRESAR", style="Redondo.TButton", command=regresar)
        self.boton1.place(x=480, y=680)

        self.boton2= ttk.Button(self.ventana, text="ENTRADA DE DATOS Y CONVERSION", style="Redondo.TButton", command=self.ventana_eddyc)
        self.boton2.place(x=40, y=130, width=340, height=40)

        self.boton3= ttk.Button(self.ventana, text="MUCHAS VARIABLES", style="Redondo.TButton", command=self.ventana_muchasvariables)
        self.boton3.place(x=430, y=230, height=40)

        self.boton6= ttk.Button(self.ventana, text="DOBLE LECTURA", style="Redondo.TButton", command=self.ventana_doblelectura)
        self.boton6.place(x=630, y=330, height=40)

        self.boton8= ttk.Button(self.ventana, text="ARREGLO", style="Redondo.TButton", command=self.ventana_arreglo)
        self.boton8.place(x=930, y=430, height=40)

    def ventana_eddyc(self):
        self.ventana_eddyc= tk.Toplevel()
        self.ventana_eddyc.title("MR | EDDYC")
        self.ventana_eddyc.geometry("850x478+580+190")

        self.fondo_eddyc= tk.PhotoImage(file=os.path.join(os.path.dirname(__file__), "programas.gif"))
        self.img_eddyc= Label(self.ventana_eddyc, image=self.fondo_eddyc)
        self.img_eddyc.pack()


        def regresar():
            self.ventana.deiconify()
            self.ventana_eddyc.destroy()

        self.boton1= ttk.Button(self.ventana_eddyc, text="CERRAR", style="Redondo.TButton", command=regresar)
        self.boton1.place(x=325, y=380)

        self.msj1= Label(self.ventana_eddyc, text="Dame un entero: ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj1.place(x=25, y=75)

        self.entry1= ttk.Entry(self.ventana_eddyc)
        self.entry1.place(x=170, y=80)
        self.entry1.config(width=30)

        self.msj2 = Label(self.ventana_eddyc, text="Dame una cadena: ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj2.place(x=25, y=124)

        self.entry2 = ttk.Entry(self.ventana_eddyc)
        self.entry2.place(x=190, y=130)
        self.entry2.config(width=30)

        self.msj3 = Label(self.ventana_eddyc, text="Dame un decimal: ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj3.place(x=25, y=175)

        self.entry3 = ttk.Entry(self.ventana_eddyc)
        self.entry3.place(x=190, y=180)
        self.entry3.config(width=30)

        self.msj4 = Label(self.ventana_eddyc, text="Dame un booleano(True o False): ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj4.place(x=25, y=235)

        self.entry4 = ttk.Entry(self.ventana_eddyc)
        self.entry4.place(x=300, y=240)
        self.entry4.config(width=30)

        self.resultado1 = Label(self.ventana_eddyc, text="", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.resultado1.place(x=500, y=75)

        self.resultado2 = Label(self.ventana_eddyc, text="", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.resultado2.place(x=500, y=130)

        self.resultado3 = Label(self.ventana_eddyc, text="", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.resultado3.place(x=500, y=175)

        self.resultado4 = Label(self.ventana_eddyc, text="", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.resultado4.place(x=500, y=235)

        self.boton6 = ttk.Button(self.ventana_eddyc, text="CONVERTIR", style="Redondo.TButton", command=self.convertir)
        self.boton6.place(x=105, y=380)

        self.boton7 = ttk.Button(self.ventana_eddyc, text="LIMPIAR", style="Redondo.TButton", command=self.limpiar1)
        self.boton7.place(x=555, y=380)

    

    def convertir(self):
        valor_entero = self.entry1.get()
        valor_decimal = self.entry3.get()
        valor_cadena = self.entry2.get()
        valor_booleano = self.entry4.get()

        try:
            ent = int(valor_entero)
            self.resultado1.config(text="Entero: " + str(ent) + ", Tipo: " + str(type(ent)))
        except ValueError:
            self.resultado1.config(text="Valor invalido para entero")

        self.resultado2.config(text="Cadena: " + valor_cadena + ", Tipo: " + str(type(valor_cadena)))

        try:
            deci = float(valor_decimal)
            self.resultado3.config(text="Decimal: " + str(deci) + ", Tipo: " + str(type(deci)))
        except ValueError:
            self.resultado3.config(text="Valor invalido para decimal")

        try:
            boo = valor_booleano.lower() == "true"
            self.resultado4.config(text="Booleano: " + str(boo) + ", Tipo: " + str(type(boo)))
        except ValueError:
            self.resultado4.config(text="Valor invalido para booleano")

    def limpiar1(self):
        self.entry1.delete(0, tk.END)
        self.entry2.delete(0, tk.END)
        self.entry3.delete(0, tk.END)
        self.entry4.delete(0, tk.END)



    def ventana_muchasvariables(self):
        self.ventana_muchasvariables = tk.Toplevel()
        self.ventana_muchasvariables.title("MR | MUCHAS VARIABLES")
        self.ventana_muchasvariables.geometry("850x478+580+190")

        self.fondo_mvariables = tk.PhotoImage(file=os.path.join(os.path.dirname(__file__), "programas.gif"))
        self.img_mvariables = tk.Label(self.ventana_muchasvariables, image=self.fondo_mvariables)
        self.img_mvariables.pack()

        def regresar():
            self.ventana.deiconify()
            self.ventana_muchasvariables.destroy()


        self.msj1 = Label(self.ventana_muchasvariables, text="Calificacion 1: ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj1.place(x=125, y=75)

        self.entry1 = ttk.Entry(self.ventana_muchasvariables)
        self.entry1.place(x=270, y=80)
        self.entry1.config(width=20)

        self.msj2 = Label(self.ventana_muchasvariables, text="Calificacion 2: ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj2.place(x=125, y=124)

        self.entry2 = ttk.Entry(self.ventana_muchasvariables)
        self.entry2.place(x=270, y=130)
        self.entry2.config(width=20)

        self.msj3 = Label(self.ventana_muchasvariables, text="Calificacion 3: ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj3.place(x=125, y=175)

        self.entry3 = ttk.Entry(self.ventana_muchasvariables)
        self.entry3.place(x=270, y=180)
        self.entry3.config(width=20)

        self.msj4 = Label(self.ventana_muchasvariables, text="Calificacion 4: ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj4.place(x=125, y=235)

        self.entry4 = ttk.Entry(self.ventana_muchasvariables)
        self.entry4.place(x=270, y=240)
        self.entry4.config(width=20)

        self.msj5 = Label(self.ventana_muchasvariables, text="Calificacion 5: ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj5.place(x=125, y=285)

        self.entry5 = ttk.Entry(self.ventana_muchasvariables)
        self.entry5.place(x=270, y=290)
        self.entry5.config(width=20)

        self.msj6 = Label(self.ventana_muchasvariables, text="MAYORES AL PROMEDIO: ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj6.place(x=530, y=145)

        self.entry6 = ttk.Entry(self.ventana_muchasvariables)
        self.entry6.place(x=560, y=180)
        self.entry6.config(width=20)

        self.boton1 = ttk.Button(self.ventana_muchasvariables, text="CERRAR", style="Redondo.TButton", command=regresar)
        self.boton1.place(x=325, y=380)

        self.boton2 = ttk.Button(self.ventana_muchasvariables, text="CALCULAR", style="Redondo.TButton", command=self.calcular_muchasvariables)
        self.boton2.place(x=105, y=380)

        self.boton3 = ttk.Button(self.ventana_muchasvariables, text="LIMPIAR", style="Redondo.TButton", command=self.limpiar2)
        self.boton3.place(x=555, y=380)


    def calcular_muchasvariables(self):
        self.calificacion1 = float(self.entry1.get())
        self.calificacion2 = float(self.entry2.get())
        self.calificacion3 = float(self.entry3.get())
        self.calificacion4 = float(self.entry4.get())
        self.calificacion5 = float(self.entry5.get())

        self.promedio = (self.calificacion1 + self.calificacion2 + self.calificacion3 + self.calificacion4 + self.calificacion5) / 5
        print("Promedio: ",self.promedio)

        self.calificaciones_mayores = 0
        if self.calificacion1 > self.promedio:
            self.calificaciones_mayores += 1
        if self.calificacion2 > self.promedio:
            self.calificaciones_mayores += 1
        if self.calificacion3 > self.promedio:
            self.calificaciones_mayores += 1
        if self.calificacion4 > self.promedio:
            self.calificaciones_mayores += 1
        if self.calificacion5 > self.promedio:
            self.calificaciones_mayores += 1

        self.entry6.delete(0, tk.END)
        self.entry6.insert(0, int(self.calificaciones_mayores))

    def limpiar2(self):
        self.entry1.delete(0, tk.END)
        self.entry2.delete(0, tk.END)
        self.entry3.delete(0, tk.END)
        self.entry4.delete(0, tk.END)
        self.entry5.delete(0, tk.END)
        self.entry6.delete(0, tk.END)





    def ventana_doblelectura(self):
        self.ventana_doblelectura = tk.Toplevel()
        self.ventana_doblelectura.title("MR | DOBLE LECTURA")
        self.ventana_doblelectura.geometry("850x478+580+190")

        self.fondo_doblelectura = tk.PhotoImage(file=os.path.join(os.path.dirname(__file__), "programas.gif"))
        self.img_doblelectura = tk.Label(self.ventana_doblelectura, image=self.fondo_doblelectura)
        self.img_doblelectura.pack()

        def regresar():
            self.ventana.deiconify()
            self.ventana_doblelectura.destroy()

        self.boton1 = ttk.Button(self.ventana_doblelectura, text="CERRAR", style="Redondo.TButton", command=regresar)
        self.boton1.place(x=325, y=380)

        self.boton2 = ttk.Button(self.ventana_doblelectura, text="CALCULAR", style="Redondo.TButton", command=self.calcular_doblelectura)
        self.boton2.place(x=105, y=380)

        self.boton3 = ttk.Button(self.ventana_doblelectura, text="LIMPIAR", style="Redondo.TButton", command=self.limpiar)
        self.boton3.place(x=555, y=380)

    
        self.msj1 = Label(self.ventana_doblelectura, text="Calificación 1:", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj1.place(x=125, y=75)
        self.entry1 = ttk.Entry(self.ventana_doblelectura)
        self.entry1.place(x=270, y=80)
        self.entry1.config(width=20)

        self.msj2 = Label(self.ventana_doblelectura, text="Calificación 2:", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj2.place(x=125, y=124)
        self.entry2 = ttk.Entry(self.ventana_doblelectura)
        self.entry2.place(x=270, y=130)
        self.entry2.config(width=20)

        self.msj3 = Label(self.ventana_doblelectura, text="Calificación 3:", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj3.place(x=125, y=175)
        self.entry3 = ttk.Entry(self.ventana_doblelectura)
        self.entry3.place(x=270, y=180)
        self.entry3.config(width=20)

        self.msj4 = Label(self.ventana_doblelectura, text="Calificación 4:", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj4.place(x=125, y=235)
        self.entry4 = ttk.Entry(self.ventana_doblelectura)
        self.entry4.place(x=270, y=240)
        self.entry4.config(width=20)

        self.msj5 = Label(self.ventana_doblelectura, text="Calificación 5:", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj5.place(x=125, y=285)
        self.entry5 = ttk.Entry(self.ventana_doblelectura)
        self.entry5.place(x=270, y=290)
        self.entry5.config(width=20)

        self.msj_resultado = Label(self.ventana_doblelectura, text="", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj_resultado.place(x=450, y=180)
        self.primer_calculo = True

    def calcular_doblelectura(self):
        if self.primer_calculo:
            calificaciones1 = []

            for entry in [self.entry1, self.entry2, self.entry3, self.entry4, self.entry5]:
                calificacion = entry.get()
                if calificacion:
                    calificaciones1.append(float(calificacion))

            if not calificaciones1:
                self.msj_resultado.config(text="No se ingresaron calificaciones")
            else:
                promedio1 = sum(calificaciones1) / len(calificaciones1)
                self.msj_resultado.config(text="Promedio (1): {:.2f}".format(promedio1))

        
            for entry in [self.entry1, self.entry2, self.entry3, self.entry4, self.entry5]:
                entry.delete(0, tk.END)

            self.primer_calculo = False 
        else:
            calificaciones2 = []

            for entry in [self.entry1, self.entry2, self.entry3, self.entry4, self.entry5]:
                calificacion = entry.get()
                if calificacion:
                    calificaciones2.append(float(calificacion))

            if not calificaciones2:
                self.msj_resultado.config(text="No se ingresaron calificaciones")
            else:
                promedio2 = sum(calificaciones2) / len(calificaciones2)
                calificaciones_mayores_al_promedio = sum(1 for calificacion in calificaciones2 if calificacion > promedio2)
                self.msj_resultado.config(text=self.msj_resultado.cget("text") + "\nPromedio (Doble lectura): {:.2f}\nCalificaciones mayores al promedio: {}".format(promedio2, calificaciones_mayores_al_promedio))

    def limpiar(self):
        self.entry1.delete(0, tk.END)
        self.entry2.delete(0, tk.END)
        self.entry3.delete(0, tk.END)
        self.entry4.delete(0, tk.END)
        self.entry5.delete(0, tk.END)

        




    def ventana_arreglo(self):
        self.ventana_arreglo = tk.Toplevel()
        self.ventana_arreglo.title("MR | ARREGLO")
        self.ventana_arreglo.geometry("850x478+580+190")

        self.fondo_arreglo = tk.PhotoImage(file=os.path.join(os.path.dirname(__file__), "programas.gif"))
        self.img_arreglo = tk.Label(self.ventana_arreglo, image=self.fondo_arreglo)
        self.img_arreglo.pack()

        def regresar():
            self.ventana.deiconify()
            self.ventana_arreglo.destroy()

        self.msj = Label(self.ventana_arreglo, text="Ingresa las calificaciones separadas por comas (ejmplo: 7.5, 8.0, 9.5):", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj.place(x=50, y=130)

        self.entry1 = ttk.Entry(self.ventana_arreglo)
        self.entry1.place(x=80, y=180)
        self.entry1.config(width=50)

        self.msj6 = Label(self.ventana_arreglo, text="MAYORES: ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj6.place(x=480, y=175)

        self.entry6 = ttk.Entry(self.ventana_arreglo)
        self.entry6.place(x=580, y=180)
        self.entry6.config(width=20)

        self.boton1 = ttk.Button(self.ventana_arreglo, text="CERRAR", style="Redondo.TButton", command=regresar)
        self.boton1.place(x=325, y=380)

        self.boton2 = ttk.Button(self.ventana_arreglo, text="CALCULAR", style="Redondo.TButton", command=self.calcular_arreglo)
        self.boton2.place(x=105, y=380)

        self.boton3 = ttk.Button(self.ventana_arreglo, text="LIMPIAR", style="Redondo.TButton", command=self.limpiara)
        self.boton3.place(x=555, y=380)


    def calcular_arreglo(self):
        self.calificaciones_text = self.entry1.get()
        self.calificaciones = [float(self.calificacion.strip()) for self.calificacion in self.calificaciones_text.split(',') if self.calificacion.strip()]

        if not self.calificaciones:
            return

        self.promedio = sum(self.calificaciones) / len(self.calificaciones)
        print("PROMEDIO: ", self.promedio)
        self.calificaciones_mayores = sum(1 for calificacion in self.calificaciones if calificacion > self.promedio)

        self.entry6.delete(0, tk.END)
        self.entry6.insert(0, str(self.calificaciones_mayores))


    def limpiara(self):
        self.entry1.delete(0, tk.END)
        self.entry6.delete(0, tk.END)


        self.ventana.mainloop()