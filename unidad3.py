from tkinter import *
from tkinter import ttk
import tkinter as tk
from tkinter import messagebox
import time
import os

class Unidad3:
    def __init__(self, ventana_principal):
        self.ventana = tk.Toplevel()
        self.ventana.title("ING  |  MIGUELROSALES")
        self.ventana.geometry("1200x797+380+130")
        self.ventana_principal = ventana_principal
        self.fondo = tk.PhotoImage(file=os.path.join(os.path.dirname(__file__), "unidades.gif"))
        self.img = Label(self.ventana, image=self.fondo)
        self.img.pack()

        self.ventana.resizable(False, False)

        self.lista = []
        def regresar():
            self.ventana_principal.deiconify()
            self.ventana.destroy()

        self.boton1 = ttk.Button(self.ventana, text="REGRESAR", style="Redondo.TButton", command=regresar)
        self.boton1.place(x=480, y=680)

        self.boton11 = ttk.Button(self.ventana,text="PILAS", style="Redondo.TButton",command=self.pilas)
        self.boton11.place(x=110, y=480, width=200, height=60,)
        self.boton11 = ttk.Button(self.ventana,text="OCULTAR", style="Redondo.TButton",command=self.destruirpi)
        self.boton11.place(x=110, y=540, width=200, height=60,)


        self.boton22 = ttk.Button(self.ventana,text="COLAS", style="Redondo.TButton",command=self.colas)
        self.boton22.place(x=490, y=480, width=200, height=60,)
        self.boton22 = ttk.Button(self.ventana,text="OCULTAR", style="Redondo.TButton",command=self.destruirco)
        self.boton22.place(x=490, y=540, width=200, height=60,)

        self.boton33 = ttk.Button(self.ventana,text="LISTAS", style="Redondo.TButton",command=self.listas)
        self.boton33.place(x=890, y=480, width=200, height=60,)
        self.boton33 = ttk.Button(self.ventana,text="OCULTAR", style="Redondo.TButton",command=self.destruirli)
        self.boton33.place(x=890, y=540, width=200, height=60,)


    def pilas(self):
        self.boton5 = ttk.Button(self.ventana, text="PILA PUSH Y POP", style="Redondo.TButton", command=self.pila_pushypop)
        self.boton5.place(x=40, y=150, height=40)
    def destruirpi(self):
        self.boton5.destroy()

    
    def colas(self):
        self.boton332 = ttk.Button(self.ventana, text="COLA SIMPLE", style="Redondo.TButton", command=self.cola_simple)
        self.boton332.place(x=270, y=90, height=40)

        self.boton442 = ttk.Button(self.ventana, text="COLA CIRCULAR", style="Redondo.TButton", command=self.cola_circular)
        self.boton442.place(x=270, y=150, height=40)

        self.boton662 = ttk.Button(self.ventana, text="COLA DOBLE", style="Redondo.TButton", command=self.cola_doble)
        self.boton662.place(x=270, y=210, height=40)

    def destruirco(self):
        self.boton332.destroy()
        self.boton442.destroy()
        self.boton662.destroy()


    def listas(self):
        self.boton33 = ttk.Button(self.ventana, text="CREAR INICIO", style="Redondo.TButton", command=self.crear_inicio)
        self.boton33.place(x=500, y=90, height=40)

        self.boton44 = ttk.Button(self.ventana, text="CREAR FINAL", style="Redondo.TButton", command=self.crear_final)
        self.boton44.place(x=500, y=150, height=40)

        self.boton66 = ttk.Button(self.ventana, text="RECORRER ITERATIVO", style="Redondo.TButton", command=self.recorrer_list_iter)
        self.boton66.place(x=500, y=210, height=40)

        self.boton67 = ttk.Button(self.ventana, text="RECORRER RECURSIVO", style="Redondo.TButton", command=self.recorrer_list_recu)
        self.boton67.place(x=500, y=270, height=40)

        self.boton68 = ttk.Button(self.ventana, text="INSERTAR INICIO", style="Redondo.TButton", command=self.insertar_inicio)
        self.boton68.place(x=500, y=330, height=40)

        self.boton32 = ttk.Button(self.ventana, text="INSERTAR FINAL", style="Redondo.TButton", command=self.insertar_final)
        self.boton32.place(x=730, y=90, height=40)

        self.boton45 = ttk.Button(self.ventana, text="INSERTAR ANTES DE", style="Redondo.TButton", command=self.insertar_antesde)
        self.boton45.place(x=730, y=150, height=40)

        self.boton64 = ttk.Button(self.ventana, text="INSERTAR DESPUES DE", style="Redondo.TButton", command=self.insertar_despuesde)
        self.boton64.place(x=730, y=210, height=40)

        self.boton69 = ttk.Button(self.ventana, text="ELIMINAR INICIO", style="Redondo.TButton", command=self.eliminar_inicio)
        self.boton69.place(x=730, y=270, height=40)

        self.boton23 = ttk.Button(self.ventana, text="ELIMINAR FINAL", style="Redondo.TButton", command=self.eliminar_final)
        self.boton23.place(x=730, y=330, height=40)

        self.boton681 = ttk.Button(self.ventana, text="ELIMINAR NODO X", style="Redondo.TButton", command=self.eliminar_nodo_x)
        self.boton681.place(x=960, y=90, height=40)

        self.boton321 = ttk.Button(self.ventana, text="ELIMINAR ANTES DE", style="Redondo.TButton", command=self.eliminar_antes_de)
        self.boton321.place(x=960, y=150, height=40)

        self.boton451 = ttk.Button(self.ventana, text="ELIMINAR DESPUES DE", style="Redondo.TButton", command=self.eliminar_despues_de)
        self.boton451.place(x=960, y=210, height=40)

        self.boton641 = ttk.Button(self.ventana, text="BUSQUEDA DESORDENADA", style="Redondo.TButton", command=self.busqueda_desordenada)
        self.boton641.place(x=960, y=270, height=40)

        self.boton691 = ttk.Button(self.ventana, text="BUSQUEDA ORDENADA", style="Redondo.TButton", command=self.busqueda_ordenada)
        self.boton691.place(x=960, y=330, height=40)

        self.boton231 = ttk.Button(self.ventana, text="BUSQUEDA RECURSIVA", style="Redondo.TButton", command=self.busqueda_recursiva)
        self.boton231.place(x=960, y=390, height=40)


    def destruirli(self):
        self.boton33.destroy()
        self.boton44.destroy()
        self.boton66.destroy()
        self.boton67.destroy()
        self.boton68.destroy()
        self.boton32.destroy()
        self.boton45.destroy()
        self.boton64.destroy()
        self.boton69.destroy()
        self.boton23.destroy()
        self.boton681.destroy()
        self.boton321.destroy()
        self.boton451.destroy()
        self.boton641.destroy()
        self.boton691.destroy()
        self.boton231.destroy()


        
    def crear_inicio(self):
        self.ventana_crear_inicio = tk.Toplevel()
        self.ventana_crear_inicio.title("MR | CREAR INICIO LISTA")
        self.ventana_crear_inicio.geometry("850x478+580+190")

        self.fondo_crear_inicio = tk.PhotoImage(file=os.path.join(os.path.dirname(__file__), "programas.gif"))
        self.img_crear_inicio = tk.Label(self.ventana_crear_inicio, image=self.fondo_crear_inicio)
        self.img_crear_inicio.pack()

        def regresar():
            self.ventana.deiconify()
            self.ventana_crear_inicio.destroy()
            
        def aceptar_crear():
            self.lista.clear()
            inicio=self.entry1.get() 
            if inicio:
                self.lista.append(inicio)
                self.entry1.delete(0, tk.END)

        
        self.msj1 = tk.Label(self.ventana_crear_inicio, text="INGRESA INICIO DE LA LISTA: ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj1.place(x=200, y=55)
        self.entry1 = tk.Entry(self.ventana_crear_inicio)
        self.entry1.place(x=200, y=100)

        self.boton1 = ttk.Button(self.ventana_crear_inicio, text="CERRAR", style="Redondo.TButton", command=regresar)
        self.boton1.place(x=325, y=380)

        self.boton6 = ttk.Button(self.ventana_crear_inicio, text="ACEPTAR", style="Redondo.TButton", command=aceptar_crear)
        self.boton6.place(x=325, y=330)

        


    def crear_final(self):
        self.ventana_crear_final= tk.Toplevel()
        self.ventana_crear_final.title("MR | CREAR FINAL LISTA")
        self.ventana_crear_final.geometry("850x478+580+190")

        self.fondo_crear_final= tk.PhotoImage(file=os.path.join(os.path.dirname(__file__), "programas.gif"))
        self.img_crear_final= tk.Label(self.ventana_crear_final, image=self.fondo_crear_final)
        self.img_crear_final.pack()

        def regresar():
            self.ventana.deiconify()
            self.ventana_crear_final.destroy()

        def aceptar_final():
            final=self.entry1.get() 
            if final:
                self.lista.append(final) 
                self.entry1.delete(0, tk.END)
        
        self.msj1 = tk.Label(self.ventana_crear_final, text="INGRESA FINAL DE LA LISTA: ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj1.place(x=200, y=55)
        self.entry1 = tk.Entry(self.ventana_crear_final)
        self.entry1.place(x=200, y=100)

        self.boton1 = ttk.Button(self.ventana_crear_final, text="CERRAR", style="Redondo.TButton", command=regresar)
        self.boton1.place(x=325, y=380)

        self.boton6 = ttk.Button(self.ventana_crear_final, text="ACEPTAR", style="Redondo.TButton", command=aceptar_final)
        self.boton6.place(x=325, y=330)


    def recorrer_list_iter(self):
        self.ventana_recorrer_list_iter= tk.Toplevel()
        self.ventana_recorrer_list_iter.title("MR | RECORRER LISTA ITERATIVA")
        self.ventana_recorrer_list_iter.geometry("850x478+580+190")

        self.fondo_recorrer_list_iter= tk.PhotoImage(file=os.path.join(os.path.dirname(__file__), "programas.gif"))
        self.img_recorrer_list_iter= tk.Label(self.ventana_recorrer_list_iter, image=self.fondo_recorrer_list_iter)
        self.img_recorrer_list_iter.pack()

        def regresar():
            self.ventana.deiconify()
            self.ventana_recorrer_list_iter.destroy()

        def recorrer_iterativo(index=0):
            if not self.lista:
                self.msj11.config(text="La lista esta vacia")
            else:
                mensaje = ""
                for elemento in self.lista:
                    mensaje += elemento + " → "
                    self.msj11.config(text=mensaje)
                    self.ventana_recorrer_list_iter.update()
                    time.sleep(0.5)

        self.msj1 = tk.Label(self.ventana_recorrer_list_iter, text="RECORRIDO DE LISTA ITERATIVO: ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj1.place(x=300, y=55)
        self.msj11 = tk.Label(self.ventana_recorrer_list_iter, text=":", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj11.place(x=170, y=105)

        self.boton1 = ttk.Button(self.ventana_recorrer_list_iter, text="CERRAR", style="Redondo.TButton", command=regresar)
        self.boton1.place(x=325, y=380)

        self.boton6 = ttk.Button(self.ventana_recorrer_list_iter, text="MOSTRAR", style="Redondo.TButton", command=recorrer_iterativo)
        self.boton6.place(x=325, y=330)


    def recorrer_list_recu(self):
        self.ventana_recorrer_list_recu= tk.Toplevel()
        self.ventana_recorrer_list_recu.title("MR | RECORRER LISTA RECURSIVA")
        self.ventana_recorrer_list_recu.geometry("850x478+580+190")

        self.fondo_recorrer_list_recu= tk.PhotoImage(file=os.path.join(os.path.dirname(__file__), "programas.gif"))
        self.img_recorrer_list_recu= tk.Label(self.ventana_recorrer_list_recu, image=self.fondo_recorrer_list_recu)
        self.img_recorrer_list_recu.pack()

        def regresar():
            self.ventana.deiconify()
            self.ventana_recorrer_list_recu.destroy()
        
        def recorrer_recursivo(index=0, mensaje=""):
            if index < len(self.lista):
                mensaje += self.lista[index] + " → "
                self.msj11.config(text=mensaje)
                self.ventana_recorrer_list_recu.update()
                self.ventana_recorrer_list_recu.after(500, recorrer_recursivo, index + 1, mensaje)

                                                      
        self.msj1 = tk.Label(self.ventana_recorrer_list_recu, text="RECORRIDO DE LISTA RECURSIVO: ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj1.place(x=300, y=55)
        self.msj11 = tk.Label(self.ventana_recorrer_list_recu, text=":", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj11.place(x=170, y=105)

        self.boton1 = ttk.Button(self.ventana_recorrer_list_recu, text="CERRAR", style="Redondo.TButton", command=regresar)
        self.boton1.place(x=325, y=380)

        self.boton6 = ttk.Button(self.ventana_recorrer_list_recu, text="MOSTRAR", style="Redondo.TButton", command=recorrer_recursivo)
        self.boton6.place(x=325, y=330)


    def insertar_inicio(self):
        self.ventana_insertar_inicio = tk.Toplevel()
        self.ventana_insertar_inicio.title("MR | INSERTAR INICIO LISTA")
        self.ventana_insertar_inicio.geometry("850x478+580+190")

        self.fondo_insertar_inicio = tk.PhotoImage(file=os.path.join(os.path.dirname(__file__), "programas.gif"))
        self.img_insertar_inicio = tk.Label(self.ventana_insertar_inicio, image=self.fondo_insertar_inicio)
        self.img_insertar_inicio.pack()

        def regresar():
            self.ventana.deiconify()
            self.ventana_insertar_inicio.destroy()

        def aceptar_insertar():
            numero=self.entry1.get() 
            if numero:
                try:
                    numero=(numero)
                except ValueError:
                    self.msj1.config(text="Ingrese un dato valido")
                    return
                self.lista.insert(0, numero)
                self.entry1.delete(0, tk.END)
                self.msj1.config(text=f"Se inserto '{numero}' al inicio de la lista")
            else:
                self.msj1.config(text="Ingresa dato antes de aceptar")


        self.msj1 = tk.Label(self.ventana_insertar_inicio, text="INSERTA INICIO LISTA: ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj1.place(x=200, y=55)
        self.entry1 = tk.Entry(self.ventana_insertar_inicio)
        self.entry1.place(x=200, y=100)

        self.boton1 = ttk.Button(self.ventana_insertar_inicio, text="CERRAR", style="Redondo.TButton", command=regresar)
        self.boton1.place(x=325, y=380)

        self.boton6 = ttk.Button(self.ventana_insertar_inicio, text="ACEPTAR", style="Redondo.TButton", command=aceptar_insertar)
        self.boton6.place(x=325, y=330)




    def insertar_final(self):
        self.ventana_insertar_final = tk.Toplevel()
        self.ventana_insertar_final.title("MR | INSERTAR FINAL LISTA")
        self.ventana_insertar_final.geometry("850x478+580+190")

        self.fondo_insertar_final = tk.PhotoImage(file=os.path.join(os.path.dirname(__file__), "programas.gif"))
        self.img_insertar_final = tk.Label(self.ventana_insertar_final, image=self.fondo_insertar_final)
        self.img_insertar_final.pack()

        def regresar():
            self.ventana.deiconify()
            self.ventana_insertar_final.destroy()

        def insertar_final():
            elemento = self.entry1.get()
            if elemento:
                self.lista.append(elemento)
                self.entry1.delete(0, tk.END) 

                self.msj1.config(text=f"Se inserto '{elemento}' al final de la lista")
            else:
                self.msj1.config(text="Ingresa un elemento antes de aceptar")


        self.msj1 = tk.Label(self.ventana_insertar_final, text="INSERTA FINAL LISTA: ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj1.place(x=200, y=55)
        self.entry1 = tk.Entry(self.ventana_insertar_final)
        self.entry1.place(x=200, y=100)

        self.boton1 = ttk.Button(self.ventana_insertar_final, text="CERRAR", style="Redondo.TButton", command=regresar)
        self.boton1.place(x=325, y=380)

        self.boton6 = ttk.Button(self.ventana_insertar_final, text="ACEPTAR", style="Redondo.TButton", command=insertar_final)
        self.boton6.place(x=325, y=330)




    def insertar_antesde(self):
        self.ventana_insertar_antesde = tk.Toplevel()
        self.ventana_insertar_antesde.title("MR | INSERTAR ANTES DE LISTA")
        self.ventana_insertar_antesde.geometry("850x478+580+190")

        self.fondo_insertar_antesde = tk.PhotoImage(file=os.path.join(os.path.dirname(__file__), "programas.gif"))
        self.img_insertar_antesde = tk.Label(self.ventana_insertar_antesde, image=self.fondo_insertar_antesde)
        self.img_insertar_antesde.pack()

        def regresar():
            self.ventana.deiconify()
            self.ventana_insertar_antesde.destroy()

        def insertar_antesde():
            elemento_antes_de=self.entry1.get()
            nuevo_elemento=self.entry2.get()
            
            if elemento_antes_de and nuevo_elemento:
                if elemento_antes_de in self.lista:
                    index=self.lista.index(elemento_antes_de)
                    self.lista.insert(index, nuevo_elemento)
                    self.entry1.delete(0, tk.END)
                    self.entry2.delete(0, tk.END)

        self.msj1 = tk.Label(self.ventana_insertar_antesde, text="INSERTA ANTES DE: ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj1.place(x=200, y=55)
        self.entry1 = tk.Entry(self.ventana_insertar_antesde)
        self.entry1.place(x=200, y=100)

        self.msj2 = tk.Label(self.ventana_insertar_antesde, text="EL NUMERO: ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj2.place(x=200, y=155)
        self.entry2 = tk.Entry(self.ventana_insertar_antesde)
        self.entry2.place(x=200, y=200)

        self.boton1 = ttk.Button(self.ventana_insertar_antesde, text="CERRAR", style="Redondo.TButton", command=regresar)
        self.boton1.place(x=325, y=380)

        self.boton6 = ttk.Button(self.ventana_insertar_antesde, text="ACEPTAR", style="Redondo.TButton", command=insertar_antesde)
        self.boton6.place(x=325, y=330)





    def insertar_despuesde(self):
        self.ventana_insertar_despuesde = tk.Toplevel()
        self.ventana_insertar_despuesde.title("MR | INSERTAR DESPUES DE LISTA")
        self.ventana_insertar_despuesde.geometry("850x478+580+190")

        self.fondo_insertar_despuesde = tk.PhotoImage(file=os.path.join(os.path.dirname(__file__), "programas.gif"))
        self.img_insertar_despuesde = tk.Label(self.ventana_insertar_despuesde, image=self.fondo_insertar_despuesde)
        self.img_insertar_despuesde.pack()

        def regresar():
            self.ventana.deiconify()
            self.ventana_insertar_despuesde.destroy()

        def insertar_despuesde():
            elemento_despues_de=self.entry1.get()
            nuevo_elemento=self.entry2.get()
            
            if elemento_despues_de and nuevo_elemento:
                if elemento_despues_de in self.lista:
                    index=self.lista.index(elemento_despues_de)
                    self.lista.insert(index + 1, nuevo_elemento)
                    self.entry1.delete(0, tk.END)
                    self.entry2.delete(0, tk.END)

        self.msj1 = tk.Label(self.ventana_insertar_despuesde, text="INSERTA DESPUES DE: ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj1.place(x=200, y=55)
        self.entry1 = tk.Entry(self.ventana_insertar_despuesde)
        self.entry1.place(x=200, y=100)

        self.msj2 = tk.Label(self.ventana_insertar_despuesde, text="EL NUMERO: ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj2.place(x=200, y=155)
        self.entry2 = tk.Entry(self.ventana_insertar_despuesde)
        self.entry2.place(x=200, y=200)

        self.boton1 = ttk.Button(self.ventana_insertar_despuesde, text="CERRAR", style="Redondo.TButton", command=regresar)
        self.boton1.place(x=325, y=380)

        self.boton6 = ttk.Button(self.ventana_insertar_despuesde, text="ACEPTAR", style="Redondo.TButton", command=insertar_despuesde)
        self.boton6.place(x=325, y=330)


    def eliminar_inicio(self):
        self.ventana_eliminar_inicio = tk.Toplevel()
        self.ventana_eliminar_inicio.title("MR | ELIMINAR INICIO DE LISTA")
        self.ventana_eliminar_inicio.geometry("850x478+580+190")

        self.fondo_eliminar_inicio = tk.PhotoImage(file=os.path.join(os.path.dirname(__file__), "programas.gif"))
        self.img_eliminar_inicio = tk.Label(self.ventana_eliminar_inicio, image=self.fondo_eliminar_inicio)
        self.img_eliminar_inicio.pack()

        def regresar():
            self.ventana.deiconify()
            self.ventana_eliminar_inicio.destroy()

        def eliminar_inicio():
            if self.lista:
                self.lista.pop(0)

                self.msj2.config(text="Se elimino el elemento inicio de la lista")

        self.msj1 = tk.Label(self.ventana_eliminar_inicio, text="ELIMINAR INICIO DE LA LISTA", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj1.place(x=350, y=55)
        self.msj2 = tk.Label(self.ventana_eliminar_inicio, text="", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj2.place(x=250, y=155)
        self.boton1 = ttk.Button(self.ventana_eliminar_inicio, text="CERRAR", style="Redondo.TButton", command=regresar)
        self.boton1.place(x=325, y=380)

        self.boton6 = ttk.Button(self.ventana_eliminar_inicio, text="ACEPTAR", style="Redondo.TButton", command=eliminar_inicio)
        self.boton6.place(x=325, y=330)

    def eliminar_final(self):
        self.ventana_eliminar_final = tk.Toplevel()
        self.ventana_eliminar_final.title("MR | ELIMINAR FINAL DE LISTA")
        self.ventana_eliminar_final.geometry("850x478+580+190")
        self.fondo_eliminar_final = tk.PhotoImage(file=os.path.join(os.path.dirname(__file__), "programas.gif"))
        self.img_eliminar_final = tk.Label(self.ventana_eliminar_final, image=self.fondo_eliminar_final)
        self.img_eliminar_final.pack()

        def regresar():
            self.ventana.deiconify()
            self.ventana_eliminar_final.destroy()

        def eliminar_final():
            if self.lista:
                self.lista.pop()

                self.msj2.config(text="Se elimino el elemento final de la lista")

        self.msj1 = tk.Label(self.ventana_eliminar_final, text="ELIMINAR FINAL DE LA LISTA", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj1.place(x=350, y=55)
        self.msj2 = tk.Label(self.ventana_eliminar_final, text="", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj2.place(x=250, y=155)
        self.boton1 = ttk.Button(self.ventana_eliminar_final, text="CERRAR", style="Redondo.TButton", command=regresar)
        self.boton1.place(x=325, y=380)

        self.boton6 = ttk.Button(self.ventana_eliminar_final, text="ACEPTAR", style="Redondo.TButton", command=eliminar_final)
        self.boton6.place(x=325, y=330)

    def eliminar_nodo_x(self):
        self.ventana_eliminar_nodo_x = tk.Toplevel()
        self.ventana_eliminar_nodo_x.title("MR | ELIMINAR NODO X LISTA")
        self.ventana_eliminar_nodo_x.geometry("850x478+580+190")


        self.fondo_eliminar_nodo_x = tk.PhotoImage(file=os.path.join(os.path.dirname(__file__), "programas.gif"))
        self.img_eliminar_nodo_x = tk.Label(self.ventana_eliminar_nodo_x, image=self.fondo_eliminar_nodo_x)
        self.img_eliminar_nodo_x.pack()

        def regresar():
            self.ventana.deiconify()
            self.ventana_eliminar_nodo_x.destroy()

        def eliminar_nodo_x():
            eliminar = self.entry1.get()
            if eliminar:
                if eliminar in self.lista:
                    self.lista.remove(eliminar)
                    self.entry1.delete(0, tk.END)

                    self.msj2.config(text="Se elimino el nodo de la lista")

        self.msj1 = tk.Label(self.ventana_eliminar_nodo_x, text="ELIMINAR NODO X DE LA LISTA", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj1.place(x=250, y=55)
        self.entry1 = tk.Entry(self.ventana_eliminar_nodo_x)
        self.entry1.place(x=250, y=100)
        self.msj2 = tk.Label(self.ventana_eliminar_nodo_x, text="", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj2.place(x=250, y=155)
        self.boton1 = ttk.Button(self.ventana_eliminar_nodo_x, text="CERRAR", style="Redondo.TButton", command=regresar)
        self.boton1.place(x=325, y=380)
        self.boton6 = ttk.Button(self.ventana_eliminar_nodo_x, text="ACEPTAR", style="Redondo.TButton", command=eliminar_nodo_x)
        self.boton6.place(x=325, y=330)


    def eliminar_antes_de(self):
        self.ventana_eliminar_antes_de = tk.Toplevel()
        self.ventana_eliminar_antes_de.title("MR | ELIMINAR ANTES DE LISTA")
        self.ventana_eliminar_antes_de.geometry("850x478+580+190")

        self.fondo_eliminar_antes_de = tk.PhotoImage(file=os.path.join(os.path.dirname(__file__), "programas.gif"))
        self.img_eliminar_antes_de = tk.Label(self.ventana_eliminar_antes_de, image=self.fondo_eliminar_antes_de)
        self.img_eliminar_antes_de.pack()

        def regresar():
            self.ventana.deiconify()
            self.ventana_eliminar_antes_de.destroy()

        def eliminar_antes_de():
            eliminar_antes_de = self.entry1.get()
            if eliminar_antes_de:
                if eliminar_antes_de in self.lista:
                    index = self.lista.index(eliminar_antes_de)
                    if index > 0:
                        del self.lista[index - 1]
                    self.entry1.delete(0, tk.END)

                    self.msj2.config(text="Se elimino antes de")

        self.msj1 = tk.Label(self.ventana_eliminar_antes_de, text="ELIMINAR ANTES DE: ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj1.place(x=200, y=55)
        self.entry1 = tk.Entry(self.ventana_eliminar_antes_de)
        self.entry1.place(x=200, y=100)
        self.msj2 = tk.Label(self.ventana_eliminar_antes_de, text="", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj2.place(x=250, y=155)
        self.boton1 = ttk.Button(self.ventana_eliminar_antes_de, text="CERRAR", style="Redondo.TButton", command=regresar)
        self.boton1.place(x=325, y=380)
        self.boton6 = ttk.Button(self.ventana_eliminar_antes_de, text="ACEPTAR", style="Redondo.TButton", command=eliminar_antes_de)
        self.boton6.place(x=325, y=330)


    def eliminar_despues_de(self):
        self.ventana_eliminar_despues_de = tk.Toplevel()
        self.ventana_eliminar_despues_de.title("MR | ELIMINAR DESPUES DE LISTA")
        self.ventana_eliminar_despues_de.geometry("850x478+580+190")

        self.fondo_eliminar_despues_de = tk.PhotoImage(file=os.path.join(os.path.dirname(__file__), "programas.gif"))
        self.img_eliminar_despues_de = tk.Label(self.ventana_eliminar_despues_de, image=self.fondo_eliminar_despues_de)
        self.img_eliminar_despues_de.pack()

        def regresar():
            self.ventana.deiconify()
            self.ventana_eliminar_despues_de.destroy()
        
        def eliminar_despues_de():
            elemento_a_eliminar_despues_de = self.entry1.get()
            if elemento_a_eliminar_despues_de:
                if elemento_a_eliminar_despues_de in self.lista:
                    index = self.lista.index(elemento_a_eliminar_despues_de)
                    if index < len(self.lista) - 1:
                        del self.lista[index + 1]
                    self.entry1.delete(0, tk.END)

                    self.msj2.config(text="Se elimino despues de")

        self.msj1 = tk.Label(self.ventana_eliminar_despues_de, text="ELIMINAR DESPUES DE: ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj1.place(x=200, y=55)
        self.entry1 = tk.Entry(self.ventana_eliminar_despues_de)
        self.entry1.place(x=200, y=100)
        self.msj2 = tk.Label(self.ventana_eliminar_despues_de, text="", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj2.place(x=250, y=155)
        self.boton1 = ttk.Button(self.ventana_eliminar_despues_de, text="CERRAR", style="Redondo.TButton", command=regresar)
        self.boton1.place(x=325, y=380)
        self.boton6 = ttk.Button(self.ventana_eliminar_despues_de, text="ACEPTAR", style="Redondo.TButton", command=eliminar_despues_de)
        self.boton6.place(x=325, y=330)


    def busqueda_desordenada(self):
        self.ventana_busqueda_desordenada = tk.Toplevel()
        self.ventana_busqueda_desordenada.title("MR | BUSQUEDA DESORDENADA")
        self.ventana_busqueda_desordenada.geometry("850x478+580+190")

        self.fondo_busqueda_desordenada = tk.PhotoImage(file=os.path.join(os.path.dirname(__file__), "programas.gif"))
        self.img_busqueda_desordenada = tk.Label(self.ventana_busqueda_desordenada, image=self.fondo_busqueda_desordenada)
        self.img_busqueda_desordenada.pack()

        def regresar():
            self.ventana.deiconify()
            self.ventana_busqueda_desordenada.destroy()

        def busqueda_desordenada():
            dato=self.entry1.get()
            if dato in self.lista:
                self.msj2.config(text=f"{dato} -- SI esta en la lista")
            else:
                self.msj2.config(text=f"{dato} -- NO esta en la lista")

        self.msj1 = tk.Label(self.ventana_busqueda_desordenada, text="BUSQUEDA DESORDENADA: ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj1.place(x=200, y=55)
        self.entry1 = tk.Entry(self.ventana_busqueda_desordenada)
        self.entry1.place(x=200, y=100)
        self.msj2 = tk.Label(self.ventana_busqueda_desordenada, text="", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj2.place(x=250, y=155)
        self.boton1 = ttk.Button(self.ventana_busqueda_desordenada, text="CERRAR", style="Redondo.TButton", command=regresar)
        self.boton1.place(x=325, y=380)
        self.boton6 = ttk.Button(self.ventana_busqueda_desordenada, text="ACEPTAR", style="Redondo.TButton", command=busqueda_desordenada)
        self.boton6.place(x=325, y=330)


    def busqueda_ordenada(self):
        self.ventana_busqueda_ordenada = tk.Toplevel()
        self.ventana_busqueda_ordenada.title("MR | BUSQUEDA ORDENADA LISTA")
        self.ventana_busqueda_ordenada.geometry("850x478+580+190")

        self.fondo_busqueda_ordenada = tk.PhotoImage(file=os.path.join(os.path.dirname(__file__), "programas.gif"))
        self.img_busqueda_ordenada = tk.Label(self.ventana_busqueda_ordenada, image=self.fondo_busqueda_ordenada)
        self.img_busqueda_ordenada.pack()

        def regresar():
            self.ventana.deiconify()
            self.ventana_busqueda_ordenada.destroy()

        def ordenada():
            buscar = self.entry1.get()
            if all(self.lista[i] <= self.lista[i + 1] for i in range(len(self.lista) - 1)):
                if buscar in self.lista:
                    self.msj2.config(text=f"{buscar} -- SI esta en la lista ordenada")
                else:
                    self.msj2.config(text=f"{buscar} -- NO esta en la lista ordenada")
            else:
                self.msj2.config(text="La lista NO esta ordenada")

        self.msj1 = tk.Label(self.ventana_busqueda_ordenada, text="BUSQUEDA ORDENADA: ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj1.place(x=200, y=55)
        self.entry1 = tk.Entry(self.ventana_busqueda_ordenada)
        self.entry1.place(x=200, y=100)
        self.msj2 = tk.Label(self.ventana_busqueda_ordenada, text="", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj2.place(x=250, y=155)
        self.boton1 = ttk.Button(self.ventana_busqueda_ordenada, text="CERRAR", style="Redondo.TButton", command=regresar)
        self.boton1.place(x=325, y=380)
        self.boton6 = ttk.Button(self.ventana_busqueda_ordenada, text="ACEPTAR", style="Redondo.TButton", command=ordenada)
        self.boton6.place(x=325, y=330)


    def busqueda_recursiva(self):
        self.ventana_busqueda_recursiva = tk.Toplevel()
        self.ventana_busqueda_recursiva.title("MR | BUSQUEDA RECURSIVA")
        self.ventana_busqueda_recursiva.geometry("850x478+580+190")

        self.fondo_busqueda_recursiva = tk.PhotoImage(file=os.path.join(os.path.dirname(__file__), "programas.gif"))
        self.img_busqueda_recursiva = tk.Label(self.ventana_busqueda_recursiva, image=self.fondo_busqueda_recursiva)
        self.img_busqueda_recursiva.pack()

        def regresar():
            self.ventana.deiconify()
            self.ventana_busqueda_recursiva.destroy()

        def buscar_recursivamente(lista, buscar):
            if not lista:
                return False
            if lista[0]==buscar:
                return True
            return buscar_recursivamente(lista[1:], buscar)

        def busqueda_recursiva():
            buscar=self.entry1.get()
            if buscar_recursivamente(self.lista, buscar):
                self.msj2.config(text=f"{buscar} -- SI esta en la lista")
            else:
                self.msj2.config(text=f"{buscar} -- NO esta en la lista")

        self.msj1 = tk.Label(self.ventana_busqueda_recursiva, text="BUSQUEDA RECURSIVA: ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj1.place(x=200, y=55)
        self.entry1 = tk.Entry(self.ventana_busqueda_recursiva)
        self.entry1.place(x=200, y=100)
        self.msj2 = tk.Label(self.ventana_busqueda_recursiva, text="", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj2.place(x=250, y=155)
        self.boton1 = ttk.Button(self.ventana_busqueda_recursiva, text="CERRAR", style="Redondo.TButton", command=regresar)
        self.boton1.place(x=325, y=380)
        self.boton6 = ttk.Button(self.ventana_busqueda_recursiva, text="ACEPTAR", style="Redondo.TButton", command=busqueda_recursiva)
        self.boton6.place(x=325, y=330)

        
##############################################################
##############################################################
##############################################################
##############################################################
##############################################################
##############################################################





        self.MAX = 0
        self.TOPE = -1
        self.PILA = []

    def Pila_Llena(self):
        return self.TOPE == self.MAX - 1

    def Pila_Vacia(self):
        return self.TOPE == -1

    def Push(self):
        if self.Pila_Llena():
            self.msj2.config(text="Desbordamiento - Pila Llena")
        else:
            DATO = self.entry3.get()
            self.TOPE += 1
            self.PILA.append(DATO)
            self.msj2.config(text="Insertado en la pila")
            self.entry3.delete(0, tk.END)

    def Pop(self):
        if self.Pila_Vacia():
            self.msj2.config(text="Subdesbordamiento - Pila Vacia")
        else:
            DATO = self.PILA.pop()
            self.TOPE -= 1
            self.msj2.config(text="Eliminado de la pila: " + str(DATO))

    def Mostrar_Pila(self):
        self.msj2.config(text="Pila: " + str(self.PILA))

    def limpiarpila_pushypop(self):
        self.entry1.delete(0, tk.END)
        self.entry3.delete(0, tk.END)

    def aceptarpila_pushypop(self):
        try:
            tamaño_pila = int(self.entry1.get())
            if tamaño_pila <= 0:
                self.msj2.config(text="Tamaño mayor que cero")
                return

            self.MAX = tamaño_pila
            self.TOPE = -1
            self.PILA = []

            self.msj2.config(text="Pila aceptada con tamaño " + str(tamaño_pila))
        except ValueError:
            self.msj2.config(text="Ingresa el tamaño de la pila")


    def pila_pushypop(self):
        self.ventana_pila_pushypop = tk.Toplevel()
        self.ventana_pila_pushypop.title("MR | PILA PUSH Y POP")
        self.ventana_pila_pushypop.geometry("850x478+580+190")

        self.fondo_pila_pushypop = tk.PhotoImage(file=os.path.join(os.path.dirname(__file__), "programas.gif"))
        self.img_pila_pushypop = tk.Label(self.ventana_pila_pushypop, image=self.fondo_pila_pushypop)
        self.img_pila_pushypop.pack()

        def regresar():
            self.ventana.deiconify()
            self.ventana_pila_pushypop.destroy()

        self.boton1 = ttk.Button(self.ventana_pila_pushypop, text="CERRAR", style="Redondo.TButton", command=regresar)
        self.boton1.place(x=325, y=380)

        self.boton5 = ttk.Button(self.ventana_pila_pushypop, text="PUSH", style="Redondo.TButton", command=self.Push)
        self.boton5.place(x=105, y=330)

        self.boton6 = ttk.Button(self.ventana_pila_pushypop, text="POP", style="Redondo.TButton", command=self.Pop)
        self.boton6.place(x=325, y=330)

        self.boton2 = ttk.Button(self.ventana_pila_pushypop, text="MOSTRAR", style="Redondo.TButton", command=self.Mostrar_Pila)
        self.boton2.place(x=105, y=380)

        self.boton3 = ttk.Button(self.ventana_pila_pushypop, text="LIMPIAR", style="Redondo.TButton", command=self.limpiarpila_pushypop)
        self.boton3.place(x=555, y=380)

        self.boton4 = ttk.Button(self.ventana_pila_pushypop, text="ACEPTAR", style="Redondo.TButton", command=self.aceptarpila_pushypop)
        self.boton4.place(x=555, y=330)

        self.msj1 = tk.Label(self.ventana_pila_pushypop, text="INGRESA TAMAÑO PILA: ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj1.place(x=200, y=55)
        self.entry1 = tk.Entry(self.ventana_pila_pushypop)
        self.entry1.place(x=200, y=100)

        self.msj3 = tk.Label(self.ventana_pila_pushypop, text="INGRESA DATOS: ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj3.place(x=200, y=155)
        self.entry3 = tk.Entry(self.ventana_pila_pushypop)
        self.entry3.place(x=200, y=200)

        self.msj2 = tk.Label(self.ventana_pila_pushypop, text="RESULTADO: ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj2.place(x=530, y=140)
    

        self.ventana.mainloop()
 

##############################################################
##############################################################
##############################################################
##############################################################
##############################################################
##############################################################

        self.MAX = 0
        self.TOPE = -1
        self.COLA = []

    def Cola_SimpleLlena(self):
        return self.TOPE == self.MAX - 1

    def Cola_SimpleVacia(self):
        return self.TOPE == -1
    
    def añadircolasimple(self):
        if self.Cola_SimpleVacia():
            self.boton6.config(state=tk.NORMAL)
        
        DATO = self.entry2.get()
        if len(self.COLA) < self.MAX:
            self.COLA.append(DATO)
            self.TOPE += 1
            self.msj2.config(text="Insertado en la cola")
            self.entry2.delete(0, tk.END)
        else:
            self.msj2.config(text="Desbordamiento - Cola Llena")
            self.boton6.config(state=tk.DISABLED)

    def eliminarcolasimple(self):
        if self.Cola_SimpleVacia():
            self.msj2.config(text="Subdesbordamiento - Cola Vacia")
            self.boton6.config(state=tk.NORMAL)
        else:
            DATO = self.COLA.pop(0)
            self.TOPE -= 1
            self.msj2.config(text="Eliminado de la cola: " + str(DATO))



    def mostrarcolasimple(self):
        self.msj2.config(text="Cola: " + str(self.COLA))

    def limpiarcolasimple(self):
        self.entry1.delete(0, tk.END)
        self.entry2.delete(0, tk.END)


    def aceptarcolasimple(self):
        try:
            tamaño_cola = int(self.entry1.get())
            if tamaño_cola <= 0:
                self.msj2.config(text="Tamaño debe ser mayor que cero")
                return

            self.MAX = tamaño_cola
            self.TOPE = -1
            self.COLA = []

            self.msj2.config(text="Cola simple aceptada con tamaño " + str(tamaño_cola))
        except ValueError:
            self.msj2.config(text="Ingresa el tamaño de la cola")

    def cola_simple(self):
        self.ventana_colasimple = tk.Toplevel()
        self.ventana_colasimple.title("MR | COLA SIMPLE")
        self.ventana_colasimple.geometry("850x478+580+190")

        self.fondo_colasimple = tk.PhotoImage(file=os.path.join(os.path.dirname(__file__), "programas.gif"))
        self.img_colasimple = tk.Label(self.ventana_colasimple, image=self.fondo_colasimple)
        self.img_colasimple.pack()

        def regresar():
            self.ventana.deiconify()
            self.ventana_colasimple.destroy()

        self.boton1 = ttk.Button(self.ventana_colasimple, text="CERRAR", style="Redondo.TButton", command=regresar)
        self.boton1.place(x=325, y=380)

        self.boton6 = ttk.Button(self.ventana_colasimple, text="AÑADIR", style="Redondo.TButton", command=self.añadircolasimple)
        self.boton6.place(x=105, y=330)

        self.boton5 = ttk.Button(self.ventana_colasimple, text="ELIMINAR", style="Redondo.TButton", command=self.eliminarcolasimple)
        self.boton5.place(x=325, y=330)

        self.boton2 = ttk.Button(self.ventana_colasimple, text="MOSTRAR", style="Redondo.TButton", command=self.mostrarcolasimple)
        self.boton2.place(x=105, y=380)

        self.boton3 = ttk.Button(self.ventana_colasimple, text="LIMPIAR", style="Redondo.TButton", command=self.limpiarcolasimple)
        self.boton3.place(x=555, y=380)

        self.boton4 = ttk.Button(self.ventana_colasimple, text="ACEPTAR", style="Redondo.TButton", command=self.aceptarcolasimple)
        self.boton4.place(x=555, y=330)

        self.msj1 = Label(self.ventana_colasimple, text="INGRESA TAMAÑO COLA SIMPLE: ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj1.place(x=200, y=55)
        self.entry1 = tk.Entry(self.ventana_colasimple)
        self.entry1.place(x=200, y=100)

        self.msj3 = Label(self.ventana_colasimple, text="INGRESA DATOS: ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj3.place(x=200, y=155)
        self.entry2 = tk.Entry(self.ventana_colasimple)
        self.entry2.place(x=200, y=200)

        self.msj2 = Label(self.ventana_colasimple, text="RESULTADO: ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj2.place(x=530, y=140)

        self.ventana.mainloop()


##############################################################
##############################################################
##############################################################
##############################################################
##############################################################
##############################################################
        self.MAX=0
        self.TOPE= -1
        self.COLA = []

    def Cola_Llena(self):
        return self.TOPE == self.MAX -1
    def Cola_Vacia(self):
        return self.TOPE == -1
    
    def añadircolacircular(self):
        if self.Cola_Llena():
            self.msj2.config(text="Desbordamiento - Cola Llena")
        else:
            DATO = self.entry2.get()
            self.TOPE += 1
            self.COLA.append(DATO)
            self.msj2.config(text="Insertado en la cola")
            self.entry2.delete(0, tk.END)

    def eliminarcolacircular(self):
        if self.Cola_Vacia():
            self.msj2.config(text="Subdesbordamiento - Cola Vacia")
        else:
            DATO = self.COLA.pop(0)
            self.TOPE -= 1
            self.msj2.config(text="Eliminado de la cola: " + str(DATO))

    def mostrarcolacircular(self):
        self.msj2.config(text="Cola: " + str(self.COLA)) 

    def limpiarcolacircular(self):
        self.entry1.delete(0,END)
        self.entry2.delete(0,END)  

    def aceptarcolacircular(self):
        try:
            tamaño_cola = int(self.entry1.get())
            if tamaño_cola <= 0:
                self.msj2.config(text="Tamaño mayor que cero")
                return

            self.MAX = tamaño_cola
            self.TOPE = -1
            self.COLA = []

            self.msj2.config(text="Cola aceptada con tamaño " + str(tamaño_cola))
        except ValueError:
            self.msj2.config(text="Ingresa el tamaño de la cola") 

    def cola_circular(self):
        self.ventana_colacircular = tk.Toplevel()
        self.ventana_colacircular.title("MR | COLA CIRCULAR")
        self.ventana_colacircular.geometry("850x478+580+190")

        self.fondo_colacircular = tk.PhotoImage(file=os.path.join(os.path.dirname(__file__), "programas.gif"))
        self.img_colacircular = tk.Label(self.ventana_colacircular, image=self.fondo_colacircular)
        self.img_colacircular.pack()

        def regresar():
            self.ventana.deiconify()
            self.ventana_colacircular.destroy()

        self.boton1 = ttk.Button(self.ventana_colacircular, text="CERRAR", style="Redondo.TButton", command=regresar)
        self.boton1.place(x=325, y=380)

        self.boton2 = ttk.Button(self.ventana_colacircular, text="AÑADIR", style="Redondo.TButton", command=self.añadircolacircular)
        self.boton2.place(x=105, y=330)

        self.boton3 = ttk.Button(self.ventana_colacircular, text="ELIMINAR", style="Redondo.TButton", command=self.eliminarcolacircular)
        self.boton3.place(x=325, y=330)

        self.boton4 = ttk.Button(self.ventana_colacircular, text="MOSTRAR", style="Redondo.TButton", command=self.mostrarcolacircular)
        self.boton4.place(x=105, y=380)


        self.boton5 = ttk.Button(self.ventana_colacircular, text="LIMPIAR", style="Redondo.TButton", command=self.limpiarcolacircular)
        self.boton5.place(x=555, y=380)

        self.boton6 = ttk.Button(self.ventana_colacircular, text="ACEPTAR", style="Redondo.TButton", command=self.aceptarcolacircular)
        self.boton6.place(x=555, y=330)

        self.msj1 = Label(self.ventana_colacircular, text="INGRESA TAMAÑO COLA CIRCULAR: ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj1.place(x=200, y=55)
        self.entry1 = tk.Entry(self.ventana_colacircular)
        self.entry1.place(x=200, y=100)

        self.msj1 = Label(self.ventana_colacircular, text="INGRESA DATOS: ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj1.place(x=200, y=155)
        self.entry2 = tk.Entry(self.ventana_colacircular)
        self.entry2.place(x=200, y=200)
        
        self.msj2= Label(self.ventana_colacircular, text="RESULTADO: ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj2.place(x=530, y=140)
 
        self.ventana.mainloop()

##############################################################
##############################################################
##############################################################
##############################################################
##############################################################
##############################################################

    def cola_doble(self):
        self.ventana_coladoble = tk.Toplevel()
        self.ventana_coladoble.title("MR | COLA DOBLE")
        self.ventana_coladoble.geometry("850x478+580+190")

        self.fondo_coladoble = tk.PhotoImage(file=os.path.join(os.path.dirname(__file__), "programas.gif"))
        self.img_coladoble = tk.Label(self.ventana_coladoble, image=self.fondo_coladoble)
        self.img_coladoble.pack()

        def regresar():
            self.ventana.deiconify()
            self.ventana_coladoble.destroy()

        self.boton1 = ttk.Button(self.ventana_coladoble, text="CERRAR", style="Redondo.TButton", command=regresar)
        self.boton1.place(x=325, y=370)

        self.boton2 = ttk.Button(self.ventana_coladoble, text="AÑADIR IZQ", style="Redondo.TButton", command=self.añadirizq)
        self.boton2.place(x=0, y=1)

        self.boton3 = ttk.Button(self.ventana_coladoble, text="ELIMINAR IZQ", style="Redondo.TButton", command=self.eliminarizq)
        self.boton3.place(x=0, y=60)

        self.boton7 = ttk.Button(self.ventana_coladoble, text="AÑADIR DER", style="Redondo.TButton", command=self.añadirder)
        self.boton7.place(x=650, y=1)

        self.boton8 = ttk.Button(self.ventana_coladoble, text="ELIMINAR DER", style="Redondo.TButton", command=self.eliminarder)
        self.boton8.place(x=650, y=60)

        self.boton4 = ttk.Button(self.ventana_coladoble, text="MOSTRAR", style="Redondo.TButton", command=self.mostrarcoladoble)
        self.boton4.place(x=325, y=320)


        self.boton5 = ttk.Button(self.ventana_coladoble, text="LIMPIAR", style="Redondo.TButton", command=self.limpiarcoladoble)
        self.boton5.place(x=325, y=420)

        self.boton6 = ttk.Button(self.ventana_coladoble, text="ACEPTAR", style="Redondo.TButton", command=self.aceptarcoladoble)
        self.boton6.place(x=325, y=90)

        self.msj1 = Label(self.ventana_coladoble, text="INGRESA TAMAÑO COLA DOBLE: ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj1.place(x=310, y=15)
        self.entry1 = tk.Entry(self.ventana_coladoble)
        self.entry1.place(x=370, y=50)

        self.entry2 = tk.Entry(self.ventana_coladoble)
        self.entry2.place(x=50, y=120)

        self.entry3 = tk.Entry(self.ventana_coladoble)
        self.entry3.place(x=690, y=120)
        
        self.msj2= Label(self.ventana_coladoble, text="RESULTADO: ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj2.place(x=130, y=250)
 
        self.ventana.mainloop()

    def aceptarcoladoble(self):
        try:
            tamaño_cola = int(self.entry1.get())
            if tamaño_cola <= 0:
                self.msj2.config(text="Tamaño debe ser mayor que cero")
                return

            self.MAX = tamaño_cola
            self.COLA = [None] * tamaño_cola
            self.INICIO_IZQ = -1
            self.INICIO_DER = tamaño_cola
            self.msj2.config(text="Cola doble con tamaño " + str(tamaño_cola))
            self.boton2.config(state=tk.NORMAL) 
            self.boton7.config(state=tk.NORMAL) 
        except ValueError:
            self.msj2.config(text="Ingresa el tamaño de la cola")

    def mostrarcoladoble(self):
        self.msj2.config(text="Cola Izq: " + str(self.COLA[:self.INICIO_DER]) + " | Cola Der: " + str(self.COLA[self.INICIO_DER:]))
    
    def limpiarcoladoble(self):
        self.entry1.delete(0, tk.END)
        self.entry2.delete(0, tk.END)
        self.entry3.delete(0, tk.END)
        self.msj2.config(text="")

    def añadirizq(self):
        if self.INICIO_IZQ < self.INICIO_DER - 1:
            dato = self.entry2.get()
            self.COLA[self.INICIO_IZQ + 1] = dato
            self.INICIO_IZQ += 1
            self.msj2.config(text="Insertado en la cola izquierda")
            self.entry2.delete(0, tk.END)
            if self.INICIO_IZQ == self.INICIO_DER - 1:
                self.boton2.config(state=tk.DISABLED)
        else:
            self.msj2.config(text="Desbordamiento - Cola Izq Llena")

    def añadirder(self):
        if self.INICIO_DER > self.INICIO_IZQ + 1:
            dato = self.entry3.get()
            self.COLA[self.INICIO_DER - 1] = dato
            self.INICIO_DER -= 1
            self.msj2.config(text="Insertado en la cola derecha")
            self.entry3.delete(0, tk.END)
            if self.INICIO_DER == self.INICIO_IZQ + 1:
                self.boton7.config(state=tk.DISABLED)
        else:
            self.msj2.config(text="Desbordamiento - Cola Der Llena")

    def eliminarizq(self):
        if self.INICIO_IZQ >= 0:
            self.COLA[self.INICIO_IZQ] = None
            self.INICIO_IZQ -= 1
            self.msj2.config(text="Eliminado de la cola izquierda")
            self.boton2.config(state=tk.NORMAL) 
        else:
            self.msj2.config(text="Subdesbordamiento - Cola Izq Vacia")

    def eliminarder(self):
        if self.INICIO_DER < self.MAX:
            self.COLA[self.INICIO_DER] = None
            self.INICIO_DER += 1
            self.msj2.config(text="Eliminado de la cola derecha")
            self.boton7.config(state=tk.NORMAL) 
        else:
            self.msj2.config(text="Subdesbordamiento - Cola Der Vacia")

            self.ventana.mainloop()

