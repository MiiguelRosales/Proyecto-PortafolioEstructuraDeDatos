from tkinter import *
from tkinter import ttk
import tkinter as tk
from tkinter import messagebox
import os

class Nodo:
    def __init__(self, info):
        self.info = info
        self.izq = None
        self.der = None

raiz=Nodo(None)

class Unidad4:
    def __init__(self, ventana_principal):
        self.ventana = tk.Toplevel()
        self.ventana.title("ING  |  MIGUELROSALES")
        self.ventana.geometry("1200x797+380+130")
        self.ventana_principal = ventana_principal
        self.fondo = tk.PhotoImage(file=os.path.join(os.path.dirname(__file__), "unidades.gif"))
        self.img = Label(self.ventana, image=self.fondo)
        self.img.pack()

        self.ventana.resizable(False, False)

        def regresar():
            self.ventana_principal.deiconify()
            self.ventana.destroy()

        self.boton1 = ttk.Button(self.ventana, text="REGRESAR", style="Redondo.TButton", command=regresar)
        self.boton1.place(x=480, y=680)
        self.boton22 = ttk.Button(self.ventana, text="ARBOLES Y GRAFOS", style="Redondo.TButton", command=self.arbolesygrafos)
        self.boton22.place(x=490, y=480, width=200, height=60,)
        self.boton22 = ttk.Button(self.ventana, text="OCULTAR", style="Redondo.TButton", command=self.destruirayg)
        self.boton22.place(x=490, y=540, width=200, height=60,)

    def arbolesygrafos(self):
        self.boton33 = ttk.Button(self.ventana, text="CREAR ARBOL", style="Redondo.TButton", command=self.crear_arbol)
        self.boton33.place(x=40, y=90, height=40)

        self.boton44 = ttk.Button(self.ventana, text="RECORRIDO PREORDEN", style="Redondo.TButton", command=self.preorden)
        self.boton44.place(x=40, y=150, height=40)

        self.boton66 = ttk.Button(self.ventana, text="RECORRIDO INORDEN", style="Redondo.TButton", command=self.inorden)
        self.boton66.place(x=40, y=210, height=40)

        self.boton67 = ttk.Button(self.ventana, text="RECORRIDO POSORDEN", style="Redondo.TButton", command=self.posorden)
        self.boton67.place(x=270, y=90, height=40)

        self.boton68 = ttk.Button(self.ventana, text="INSERTAR EN EL ARBOL", style="Redondo.TButton", command=self.insertar_arbol)
        self.boton68.place(x=270, y=150, height=40)

        self.boton32 = ttk.Button(self.ventana, text="ELIMINAR EN EL ARBOL", style="Redondo.TButton", command=self.eliminar_arbol)
        self.boton32.place(x=270, y=210, height=40)

        self.boton45 = ttk.Button(self.ventana, text="BUSCAR EN EL ARBOL", style="Redondo.TButton", command=self.buscar_arbol)
        self.boton45.place(x=270, y=270, height=40)

    def destruirayg(self):
        self.boton33.destroy()
        self.boton44.destroy()
        self.boton66.destroy()
        self.boton67.destroy()
        self.boton68.destroy()
        self.boton32.destroy()
        self.boton45.destroy()

    def crear_arbol(self):
        self.ventana_crear_arbol = tk.Toplevel()
        self.ventana_crear_arbol.title("MR | CREAR ARBOL")
        self.ventana_crear_arbol.geometry("850x478+580+190")

        self.fondo_crear_arbol = tk.PhotoImage(file=os.path.join(os.path.dirname(__file__), "programas.gif"))
        self.img_crear_arbol = tk.Label(self.ventana_crear_arbol, image=self.fondo_crear_arbol)
        self.img_crear_arbol.pack()

        def regresar():
            self.ventana.deiconify()
            self.ventana_crear_arbol.destroy()

        def aceptar_crear():
            try:
                valor_ingresado = int(self.entry1.get())
                raiz.info = valor_ingresado
                raiz.izq = Nodo(None)
                raiz.der = Nodo(None)
                messagebox.showinfo("Exito", f"Arbol creado con el valor {valor_ingresado}")
            except ValueError:
                messagebox.showerror("Error", "Por favor, ingrese un valor entero valido")


        self.msj1 = tk.Label(self.ventana_crear_arbol, text="INGRESA EL PRIMER ARBOL: ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj1.place(x=200, y=55)
        self.entry1 = tk.Entry(self.ventana_crear_arbol)
        self.entry1.place(x=200, y=100)

        self.boton1 = ttk.Button(self.ventana_crear_arbol, text="CERRAR", style="Redondo.TButton", command=regresar)
        self.boton1.place(x=325, y=380)

        self.boton6 = ttk.Button(self.ventana_crear_arbol, text="ACEPTAR", style="Redondo.TButton", command=aceptar_crear)
        self.boton6.place(x=325, y=330)

    def preorden(self):
        self.ventana_preorden= tk.Toplevel()
        self.ventana_preorden.title("MR | RECORRER PREORDEN")
        self.ventana_preorden.geometry("850x478+580+190")

        self.fondo_preorden= tk.PhotoImage(file=os.path.join(os.path.dirname(__file__), "programas.gif"))
        self.img_preorden= tk.Label(self.ventana_preorden, image=self.fondo_preorden)
        self.img_preorden.pack()

        def regresar():
            self.ventana.deiconify()
            self.ventana_preorden.destroy()
        
        def recorrer_preorden(nodo, resultado):
            if nodo:
                resultado.append(str(nodo.info))
                recorrer_preorden(nodo.izq, resultado)
                recorrer_preorden(nodo.der, resultado) 

        resultado_preorden = []
        recorrer_preorden(raiz, resultado_preorden)
        resultado_texto = "Preorden: " + " -> ".join(resultado_preorden)
        resultado_label = tk.Label(self.ventana_preorden, text=resultado_texto, font=("Arial", 12), bg="#decf2f")
        resultado_label.place(x=10, y=150)
                                                        
        self.msj1 = tk.Label(self.ventana_preorden, text="RECORRIDO PREORDEN", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj1.place(x=300, y=55)

        self.boton1 = ttk.Button(self.ventana_preorden, text="CERRAR", style="Redondo.TButton", command=regresar)
        self.boton1.place(x=325, y=380)



    def inorden(self):
        self.ventana_inorden = tk.Toplevel()
        self.ventana_inorden.title("MR | RECORRER INORDEN")
        self.ventana_inorden.geometry("850x478+580+190")

        self.fondo_inorden = tk.PhotoImage(file=os.path.join(os.path.dirname(__file__), "programas.gif"))
        self.img_inorden = tk.Label(self.ventana_inorden, image=self.fondo_inorden)
        self.img_inorden.pack()

        def regresar():
            self.ventana.deiconify()
            self.ventana_inorden.destroy()

        def recorrer_inorden(nodo, resultado):
            if nodo:
                recorrer_inorden(nodo.izq, resultado)
                resultado.append(str(nodo.info))
                recorrer_inorden(nodo.der, resultado)

        resultado_inorden = []
        recorrer_inorden(raiz, resultado_inorden)
        resultado_texto = "Inorden: " + " -> ".join(resultado_inorden)
        resultado_label = tk.Label(self.ventana_inorden, text=resultado_texto, font=("Arial", 12), bg="#decf2f")
        resultado_label.place(x=10, y=150)

        self.msj1 = tk.Label(self.ventana_inorden, text="RECORRIDO INORDEN", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj1.place(x=300, y=55)

        self.boton1 = ttk.Button(self.ventana_inorden, text="CERRAR", style="Redondo.TButton", command=regresar)
        self.boton1.place(x=325, y=380)



    def posorden(self):
        self.ventana_posorden = tk.Toplevel()
        self.ventana_posorden.title("MR | RECORRER POSORDEN")
        self.ventana_posorden.geometry("850x478+580+190")

        self.fondo_posorden = tk.PhotoImage(file=os.path.join(os.path.dirname(__file__), "programas.gif"))
        self.img_posorden = tk.Label(self.ventana_posorden, image=self.fondo_posorden)
        self.img_posorden.pack()

        def regresar():
            self.ventana.deiconify()
            self.ventana_posorden.destroy()

        def recorrer_posorden(nodo, resultado):
            if nodo:
                recorrer_posorden(nodo.izq, resultado)
                recorrer_posorden(nodo.der, resultado)
                resultado.append(str(nodo.info))

        resultado_posorden = []
        recorrer_posorden(raiz, resultado_posorden)
        resultado_texto = "Posorden: " + " -> ".join(resultado_posorden)
        resultado_label = tk.Label(self.ventana_posorden, text=resultado_texto, font=("Arial", 12), bg="#decf2f")
        resultado_label.place(x=10, y=150)

        self.msj1 = tk.Label(self.ventana_posorden, text="RECORRIDO POSORDEN", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj1.place(x=300, y=55)

        self.boton1 = ttk.Button(self.ventana_posorden, text="CERRAR", style="Redondo.TButton", command=regresar)
        self.boton1.place(x=325, y=380)



    def insertar_arbol(self):
        self.ventana_insertar_arbol = tk.Toplevel()
        self.ventana_insertar_arbol.title("MR | INSERTAR EN EL ARBOL")
        self.ventana_insertar_arbol.geometry("850x478+580+190")

        self.fondo_insertar_arbol = tk.PhotoImage(file=os.path.join(os.path.dirname(__file__), "programas.gif"))
        self.img_insertar_arbol = tk.Label(self.ventana_insertar_arbol, image=self.fondo_insertar_arbol)
        self.img_insertar_arbol.pack()

        def regresar():
            self.ventana.deiconify()
            self.ventana_insertar_arbol.destroy()

        def insertar_valor():
            try:
                valor = int(self.entry_valor.get())
                self.insertar_abb(raiz, valor) 
                messagebox.showinfo("Exito", f"Valor {valor} insertado en el arbol")
            except ValueError:
                messagebox.showerror("Error", "Por favor, ingrese un valor entero valido")

        self.msj1 = tk.Label(self.ventana_insertar_arbol, text="INGRESA EL VALOR A INSERTAR EN EL ARBOL: ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj1.place(x=200, y=55)
        self.entry_valor = tk.Entry(self.ventana_insertar_arbol)
        self.entry_valor.place(x=200, y=100)

        self.boton1 = ttk.Button(self.ventana_insertar_arbol, text="CERRAR", style="Redondo.TButton", command=regresar)
        self.boton1.place(x=325, y=380)

        self.boton_insertar = ttk.Button(self.ventana_insertar_arbol, text="INSERTAR", style="Redondo.TButton", command=insertar_valor)
        self.boton_insertar.place(x=325, y=330)

    def insertar_abb(self,apnodo, infor):
        if apnodo is None:
            return Nodo(infor)  
        if apnodo.info is None:
            apnodo.info = infor
        elif infor < apnodo.info:
            apnodo.izq = self.insertar_abb(apnodo.izq, infor)
        elif infor > apnodo.info:
            apnodo.der = self.insertar_abb(apnodo.der, infor)
        return apnodo


    def eliminar_arbol(self):
        self.ventana_eliminar_arbol = tk.Toplevel()
        self.ventana_eliminar_arbol.title("MR | ELIMINAR EN EL ARBOL")
        self.ventana_eliminar_arbol.geometry("850x478+580+190")

        self.fondo_eliminar_arbol = tk.PhotoImage(file=os.path.join(os.path.dirname(__file__), "programas.gif"))
        self.img_eliminar_arbol = tk.Label(self.ventana_eliminar_arbol, image=self.fondo_eliminar_arbol)
        self.img_eliminar_arbol.pack()

        def regresar():
            self.ventana.deiconify()
            self.ventana_eliminar_arbol.destroy()

        def eliminar_valor():
            try:
                valor = int(self.entry_valor.get())
                nodo_encontrado = self.buscar_abb(raiz, valor)
                if nodo_encontrado is not None:
                    self.eliminar_abb(raiz, valor)
                    messagebox.showinfo("Exito", f"Valor {valor} eliminado del arbol")
                else:
                    messagebox.showerror("Error", f"El valor {valor} no existe en el arbol")
            except ValueError:
                messagebox.showerror("Error", "Por favor, ingrese un valor entero valido")
            
        self.msj1 = tk.Label(self.ventana_eliminar_arbol, text="INGRESA EL VALOR A ELIMINAR DEL ARBOL: ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj1.place(x=200, y=55)
        self.entry_valor = tk.Entry(self.ventana_eliminar_arbol)
        self.entry_valor.place(x=200, y=100)

        self.boton1 = ttk.Button(self.ventana_eliminar_arbol, text="CERRAR", style="Redondo.TButton", command=regresar)
        self.boton1.place(x=325, y=380)

        self.boton_eliminar = ttk.Button(self.ventana_eliminar_arbol, text="ELIMINAR", style="Redondo.TButton", command=eliminar_valor)
        self.boton_eliminar.place(x=325, y=330)

    def eliminar_abb(self,apnodo, infor):
        if apnodo is not None:
            if infor < apnodo.info:
                apnodo.izq = self.eliminar_abb(apnodo.izq, infor)
            elif infor > apnodo.info:
                apnodo.der = self.eliminar_abb(apnodo.der, infor)
            else:
                if apnodo.izq is None:
                    apnodo = apnodo.der
                elif apnodo.der is None:
                    apnodo = apnodo.izq
                else:
                    aux = apnodo.izq
                    bo = False
                    while aux.der is not None:
                        aux1 = aux
                        aux = aux.der
                        bo = True
                    apnodo.info = aux.info
                    if bo:
                        aux1.der = aux.izq
                    else:
                        apnodo.izq = aux.izq
        return apnodo


    def buscar_arbol(self):
        self.ventana_buscar_arbol = tk.Toplevel()
        self.ventana_buscar_arbol.title("MR | BUSCAR EN EL ARBOL")
        self.ventana_buscar_arbol.geometry("850x478+580+190")

        self.fondo_buscar_arbol = tk.PhotoImage(file=os.path.join(os.path.dirname(__file__), "programas.gif"))
        self.img_buscar_arbol = tk.Label(self.ventana_buscar_arbol, image=self.fondo_buscar_arbol)
        self.img_buscar_arbol.pack()

        def regresar():
            self.ventana.deiconify()
            self.ventana_buscar_arbol.destroy()

        def buscar_valor():
            try:
                valor = int(self.entry_valor.get())
                resultado = self.buscar_abb(raiz, valor)
                if resultado is not None:
                    messagebox.showinfo("Exito", f"Valor {valor} encontrado en el arbol")
                else:
                    messagebox.showinfo("Exito", f"Valor {valor} no encontrado en el arbol")
            except ValueError:
                messagebox.showerror("Error", "Por favor, ingrese un valor entero valido")

        self.msj1 = tk.Label(self.ventana_buscar_arbol, text="INGRESA EL VALOR A BUSCAR EN EL ARBOL: ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj1.place(x=200, y=55)
        self.entry_valor = tk.Entry(self.ventana_buscar_arbol)
        self.entry_valor.place(x=200, y=100)

        self.boton1 = ttk.Button(self.ventana_buscar_arbol, text="CERRAR", style="Redondo.TButton", command=regresar)
        self.boton1.place(x=325, y=380)

        self.boton_buscar = ttk.Button(self.ventana_buscar_arbol, text="BUSCAR", style="Redondo.TButton", command=buscar_valor)
        self.boton_buscar.place(x=325, y=330)

    def buscar_abb(self, apnodo, infor):
        if apnodo is None:
            return None
        if apnodo.info is None:
            return None

        if infor < apnodo.info:
            return self.buscar_abb(apnodo.izq, infor)
        elif infor > apnodo.info:
            return self.buscar_abb(apnodo.der, infor)
        else:
            return apnodo



