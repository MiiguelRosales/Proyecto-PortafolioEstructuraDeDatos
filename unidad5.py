from tkinter import *
from tkinter import ttk
import tkinter as tk
from tkinter import messagebox
import time
import math
import io
import os
from tkinter import filedialog


class Unidad5:
    def __init__(self,ventana_principal):
        self.ventana = tk.Toplevel()
        self.ventana.title("ING  |  MIGUELROSALES")
        self.ventana.geometry("1200x797+380+130")
        self.ventana_principal = ventana_principal
        self.fondo = tk.PhotoImage(file=os.path.join(os.path.dirname(__file__), "unidades.gif"))
        self.img = Label(self.ventana,image=self.fondo)
        self.img.pack()

        self.ventana.resizable(False,False)

        def regresar():
            self.ventana_principal.deiconify() 
            self.ventana.destroy()


        self.boton221 = ttk.Button(self.ventana,text="ORDENACION INTERNA", style="Redondo.TButton",command=self.internas)
        self.boton221.place(x=280, y=470, width=200, height=60,)
        self.boton342 = ttk.Button(self.ventana,text="OCULTAR", style="Redondo.TButton",command=self.destruirint)
        self.boton342.place(x=280, y=540, width=200, height=60,)

        self.boton1121 = ttk.Button(self.ventana,text="ORDENACION EXTERNA", style="Redondo.TButton",command=self.externas)
        self.boton1121.place(x=740, y=470, width=200, height=60,)
        self.boton1142 = ttk.Button(self.ventana,text="OCULTAR", style="Redondo.TButton",command=self.destruirext)
        self.boton1142.place(x=740, y=540, width=200, height=60,)

        self.boton1 = ttk.Button(self.ventana,text="REGRESAR", style="Redondo.TButton", command=regresar)
        self.boton1.place(x=480, y=680)

    def internas(self):
        self.boton332 = ttk.Button(self.ventana, text="BURBUJA MENOR", style="Redondo.TButton", command=self.bu_menor)
        self.boton332.place(x=150, y=90, height=40)
        self.boton442 = ttk.Button(self.ventana, text="BURBUJA MAYOR", style="Redondo.TButton", command=self.bu_mayor)
        self.boton442.place(x=150, y=150, height=40)
        self.boton662 = ttk.Button(self.ventana, text="BURBUJA SEÑAL", style="Redondo.TButton", command=self.bu_señal)
        self.boton662.place(x=150, y=210, height=40)
        self.boton242 = ttk.Button(self.ventana, text="QUICKSORT", style="Redondo.TButton", command=self.metodo_quicksort)
        self.boton242.place(x=380, y=90, height=40)
        self.boton4142 = ttk.Button(self.ventana, text="SHELLSORT", style="Redondo.TButton", command=self.metodo_shellsort)
        self.boton4142.place(x=380, y=150, height=40)
        self.boton3142 = ttk.Button(self.ventana, text="RADIX", style="Redondo.TButton", command=self.metodo_radix)
        self.boton3142.place(x=380, y=210, height=40)
    def destruirint(self):
        self.boton332.destroy()
        self.boton442.destroy()
        self.boton662.destroy()
        self.boton242.destroy()
        self.boton4142.destroy()
        self.boton3142.destroy()



    def externas(self):
        self.boton3321 = ttk.Button(self.ventana, text="INTERCALACION", style="Redondo.TButton", command=self.intercalacion)
        self.boton3321.place(x=750, y=90, height=40)
        self.boton4421 = ttk.Button(self.ventana, text="MEZCLA DIRECTA", style="Redondo.TButton", command=self.mezcladire)
        self.boton4421.place(x=750, y=150, height=40)
        self.boton6621 = ttk.Button(self.ventana, text="MEZCLA NATURAL", style="Redondo.TButton", command=self.mezclanatu)
        self.boton6621.place(x=750, y=210, height=40)
    def destruirext(self):
        self.boton3321.destroy()
        self.boton4421.destroy()
        self.boton6621.destroy()


    def intercalacion(self):
        self.ventana_intercalacion=tk.Toplevel()
        self.ventana_intercalacion.title("MR | INTERCALACION")
        self.ventana_intercalacion.geometry("850x478+580+190")

        self.fondo_intercalacion=tk.PhotoImage(file=os.path.join(os.path.dirname(__file__), "programas.gif"))
        self.img_intercalacion=tk.Label(self.ventana_intercalacion, image=self.fondo_intercalacion)
        self.img_intercalacion.pack()

        self.msj1=tk.Label(self.ventana_intercalacion, text="SELECCIONA ARCHIVO 1:", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj1.place(x=200, y=15)
        self.entry19=tk.Entry(self.ventana_intercalacion)
        self.entry19.place(x=200, y=45)

        self.msj2=tk.Label(self.ventana_intercalacion, text="SELECCIONA ARCHIVO 2:", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj2.place(x=200, y=65)
        self.entry29=tk.Entry(self.ventana_intercalacion)
        self.entry29.place(x=200, y=95)

        self.boton1=ttk.Button(self.ventana_intercalacion, text="CERRAR", style="Redondo.TButton", command=self.regresar3)
        self.boton1.place(x=210, y=380)
        self.boton6=ttk.Button(self.ventana_intercalacion, text="BUSCAR", style="Redondo.TButton", command=self.buscar3)
        self.boton6.place(x=110, y=330)
        self.boton7=ttk.Button(self.ventana_intercalacion, text="ORDENAR", style="Redondo.TButton", command=self.ordenar3)
        self.boton7.place(x=310, y=330)

        self.resultado=tk.Label(self.ventana_intercalacion, text="", font=("Impact", 12))
        self.resultado.place(x=530, y=10)

        self.boton71=ttk.Button(self.ventana_intercalacion, text="UBICACION ARCHIVOS", style="Redondo.TButton", command=self.mostrar_directorio_f3)
        self.boton71.place(x=210, y=270)

    def buscar3(self):
        filename1 = 'Archivo1_Intercalacion.txt' 
        filename2 = 'Archivo2_Intercalacion.txt' 
        
        if not os.path.exists(filename1):
            messagebox.showwarning("Archivo no encontrado", f"No se encontro el archivo '{filename1}'")
            return
        
        if not os.path.exists(filename2):
            messagebox.showwarning("Archivo no encontrado", f"No se encontro el archivo '{filename2}'")
            return

        self.entry19.delete(0, tk.END)
        self.entry19.insert(tk.END, filename1)

        self.entry29.delete(0, tk.END)
        self.entry29.insert(tk.END, filename2)

    def ordenar3(self):
        archivo1 = self.entry19.get()
        archivo2 = self.entry29.get()
        archivo3 = "ORDENADO_Intercalacion.txt"
        
        
        if archivo1 and archivo2:
            contenido_resultado, tiempo_transcurrido = self.intercalar(archivo1, archivo2, archivo3)
            self.mostrar_resultado(contenido_resultado, tiempo_transcurrido)

    def intercalar(self, f1, f2, f3):
        tiempo_inicio = time.time()
        with open(f1, 'r') as archivo1, open(f2, 'r') as archivo2:
            with open(f3, 'w') as archivo3:
                r1 = None
                r2 = None
                try:
                    r1 = int(archivo1.readline())
                except ValueError:
                    pass
                try:
                    r2 = int(archivo2.readline())
                except ValueError:
                    pass
                while r1 is not None or r2 is not None:
                    if r1 is not None and (r2 is None or r1 < r2):
                        archivo3.write(str(r1) + '\n')
                        try:
                            r1 = int(archivo1.readline())
                        except ValueError:
                            r1 = None
                    elif r2 is not None and (r1 is None or r1 > r2):
                        archivo3.write(str(r2) + '\n')
                        try:
                            r2 = int(archivo2.readline())
                        except ValueError:
                            r2 = None
                    else:
                        archivo3.write(str(r1) + '\n')
                        try:
                            r1 = int(archivo1.readline())
                        except ValueError:
                            r1 = None
                        try:
                            r2 = int(archivo2.readline())
                        except ValueError:
                            r2 = None
        tiempo_fin = time.time()
        tiempo_transcurrido = tiempo_fin - tiempo_inicio
        try:
            with open(f3, 'r') as archivo_resultado:
                contenido_resultado = archivo_resultado.read()
                return contenido_resultado, tiempo_transcurrido
        except FileNotFoundError:
            return None, tiempo_transcurrido
    def mostrar_resultado(self, contenido_resultado, tiempo_transcurrido):
        if contenido_resultado:
            tiempo_transcurrido = round(tiempo_transcurrido, 6)
            self.resultado.config(text=f"Contenido ORDENADO_Intercalacion:\n{contenido_resultado}\nTiempo transcurrido: {tiempo_transcurrido} segundos")
        else:
            self.resultado.config(text=f"Archivo no encontrado")
    def regresar3(self):
        self.ventana.deiconify()
        self.ventana_intercalacion.destroy()

    def mostrar_directorio_f3(self):
        try:
            ruta_f3 = os.path.abspath('ORDENADO_Intercalacion.txt')
            os.startfile(os.path.dirname(ruta_f3))
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo abrir")









    def mezcladire(self):
        self.ventana_mezcladire=tk.Toplevel()
        self.ventana_mezcladire.title("MR | MEZCLA DIRECTA")
        self.ventana_mezcladire.geometry("850x478+580+190")

        self.fondo_mezcladire=tk.PhotoImage(file=os.path.join(os.path.dirname(__file__), "programas.gif"))
        self.img_mezcladire=tk.Label(self.ventana_mezcladire, image=self.fondo_mezcladire)
        self.img_mezcladire.pack()

        self.msj1=tk.Label(self.ventana_mezcladire, text="SELECCIONA ARCHIVO 1:", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj1.place(x=335, y=15)
        self.entry19=tk.Entry(self.ventana_mezcladire)
        self.entry19.place(x=365, y=45)
        self.boton1=ttk.Button(self.ventana_mezcladire, text="CERRAR", style="Redondo.TButton", command=self.regresar4)
        self.boton1.place(x=330, y=380)
        self.boton6=ttk.Button(self.ventana_mezcladire, text="BUSCAR", style="Redondo.TButton", command=self.buscar4)
        self.boton6.place(x=230, y=330)
        self.boton7=ttk.Button(self.ventana_mezcladire, text="ORDENAR", style="Redondo.TButton", command=self.ordenar4)
        self.boton7.place(x=430, y=330)
        self.resultado=tk.Label(self.ventana_mezcladire, text="", font=("Impact", 12))
        self.resultado.place(x=30, y=100)
        self.boton71=ttk.Button(self.ventana_mezcladire, text="UBICACION ARCHIVO", style="Redondo.TButton", command=self.mostrar_ubimd)
        self.boton71.place(x=330, y=270)
    def buscar4(self):
        filename1 = 'Archivo_MezclaDirecta.txt'
        
        if not os.path.exists(filename1):
            messagebox.showwarning("Archivo no encontrado", f"No se encontro el archivo '{filename1}'")
            return
        self.entry19.delete(0, tk.END)
        self.entry19.insert(tk.END, filename1)

    def ordenar4(self):
        archivo = self.entry19.get()
        
        if archivo:
            contenido_resultado, tiempo_transcurrido = self.mezcla_directa(archivo)
            self.mostrar_resultadod(contenido_resultado, tiempo_transcurrido)

    def mezcla_directa(self, ruta_archivo):
        try:
            tiempo_inicio = time.time()

            with open(ruta_archivo, 'r') as archivo:
                numeros = archivo.read().split(',')
                numeros = [int(num) for num in numeros]

            numeros.sort()

            ultimo_numero = numeros.pop()
            if ultimo_numero == '':
                ultimo_numero = float('-inf')
            numeros.append(ultimo_numero)

            tiempo_fin = time.time()
            tiempo_transcurrido = tiempo_fin - tiempo_inicio

            nombre_nuevo_archivo = 'ORDENADO_MezclaDirecta.txt'
            with open(nombre_nuevo_archivo, 'w') as archivo_resultado:
                archivo_resultado.write(','.join(map(str, numeros)))

            with open(nombre_nuevo_archivo, 'r') as archivo_lectura:
                contenido_resultado = archivo_lectura.read()
                return contenido_resultado, tiempo_transcurrido

        except FileNotFoundError:
            return None, 0
        
    def mostrar_resultadod(self, contenido_resultado, tiempo_transcurrido):
        if contenido_resultado:
            tiempo_transcurrido = round(tiempo_transcurrido, 6)
            self.resultado.config(text=f"Contenido ORDENADO_MezclaDirecta:\n{contenido_resultado}\nTiempo transcurrido: {tiempo_transcurrido} segundos")
        else:
            self.resultado.config(text=f"Archivo no encontrado")

    def regresar4(self):
        self.ventana.deiconify()
        self.ventana_mezcladire.destroy()

    def mostrar_ubimd(self):
        try:
            ruta_f3 = os.path.abspath('ORDENADO_MezclaDirecta.txt')
            os.startfile(os.path.dirname(ruta_f3))
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo abrir")


    
    def mezclanatu(self):
        self.ventana_mezcla_natural=tk.Toplevel()
        self.ventana_mezcla_natural.title("MR | MEZCLA NATURAL")
        self.ventana_mezcla_natural.geometry("850x478+580+190")

        self.fondo_mezcla_natural=tk.PhotoImage(file=os.path.join(os.path.dirname(__file__), "programas.gif"))
        self.img_mezcla_natural=tk.Label(self.ventana_mezcla_natural, image=self.fondo_mezcla_natural)
        self.img_mezcla_natural.pack()

        self.msj1=tk.Label(self.ventana_mezcla_natural, text="SELECCIONA ARCHIVO 1:", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj1.place(x=335, y=15)
        self.entry19=tk.Entry(self.ventana_mezcla_natural)
        self.entry19.place(x=365, y=45)
        self.boton1=ttk.Button(self.ventana_mezcla_natural, text="CERRAR", style="Redondo.TButton", command=self.regresar5)
        self.boton1.place(x=330, y=380)
        self.boton6=ttk.Button(self.ventana_mezcla_natural, text="BUSCAR", style="Redondo.TButton", command=self.buscar5)
        self.boton6.place(x=230, y=330)
        self.boton7=ttk.Button(self.ventana_mezcla_natural, text="ORDENAR", style="Redondo.TButton", command=self.ordenar5)
        self.boton7.place(x=430, y=330)
        self.resultado=tk.Label(self.ventana_mezcla_natural, text="", font=("Impact", 12))
        self.resultado.place(x=30, y=100)
        self.boton71=ttk.Button(self.ventana_mezcla_natural, text="UBICACION ARCHIVO", style="Redondo.TButton", command=self.mostrar_ubimn)
        self.boton71.place(x=330, y=270)

    def buscar5(self):
        filename1 = 'Archivo_MezclaNatural.txt'
        
        if not os.path.exists(filename1):
            messagebox.showwarning("Archivo no encontrado", f"No se encontro el archivo '{filename1}'")
            return
        self.entry19.delete(0, tk.END)
        self.entry19.insert(tk.END, filename1)

    def ordenar5(self):
        archivo = self.entry19.get()
        
        if archivo:
            contenido_resultado, tiempo_transcurrido = self.mezcla_natural_sort(archivo)
            self.mostrar_resultadon(contenido_resultado, tiempo_transcurrido)

    def mezcla_natural_sort(self, ruta_archivo):
        try:
            tiempo_inicio = time.time()

            with open(ruta_archivo, 'r') as archivo:
                numeros = archivo.read().split(',')
                numeros = [int(num) for num in numeros]

            numeros = self.mezcla_natural_algorithm(numeros)

            tiempo_fin = time.time()
            tiempo_transcurrido = tiempo_fin - tiempo_inicio

            nombre_nuevo_archivo = 'ORDENADO_MezclaNatural.txt'
            with open(nombre_nuevo_archivo, 'w') as archivo_resultado:
                archivo_resultado.write(','.join(map(str, numeros)))

            with open(nombre_nuevo_archivo, 'r') as archivo_lectura:
                contenido_resultado = archivo_lectura.read()
                return contenido_resultado, tiempo_transcurrido

        except FileNotFoundError:
            return None, 0

    def mezcla_natural_algorithm(self, numeros):
        def merge(arr, l, m, r):
            n1 = m - l + 1
            n2 = r - m

            L = [0] * (n1)
            R = [0] * (n2)

            for i in range(0, n1):
                L[i] = arr[l + i]

            for j in range(0, n2):
                R[j] = arr[m + 1 + j]

            i = 0
            j = 0
            k = l

            while i < n1 and j < n2:
                if L[i] <= R[j]:
                    arr[k] = L[i]
                    i += 1
                else:
                    arr[k] = R[j]
                    j += 1
                k += 1

            while i < n1:
                arr[k] = L[i]
                i += 1
                k += 1

            while j < n2:
                arr[k] = R[j]
                j += 1
                k += 1

        n = len(numeros)
        curr_size = 1

        while curr_size <= n - 1:
            left = 0
            while left < n - 1:
                mid = min(left + curr_size - 1, n - 1)
                right = min((left + 2 * curr_size - 1), (n - 1))
                merge(numeros, left, mid, right)
                left += 2 * curr_size
            curr_size = 2 * curr_size

        return numeros

    def mostrar_resultadon(self, contenido_resultado, tiempo_transcurrido):
        if contenido_resultado:
            tiempo_transcurrido = round(tiempo_transcurrido, 6)
            self.resultado.config(text=f"Contenido ORDENADO_MezclaNatural:\n{contenido_resultado}\nTiempo transcurrido: {tiempo_transcurrido} segundos")
        else:
            self.resultado.config(text=f"Archivo no encontrado")
    def regresar5(self):
        self.ventana.deiconify()
        self.ventana_mezcla_natural.destroy()

    def mostrar_ubimn(self):
        try:
            ruta_f3 = os.path.abspath('ORDENADO_MezclaNatural.txt')
            os.startfile(os.path.dirname(ruta_f3))
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo abrir")



    def metodo_quicksort(self):
        self.ventana_quicksort = tk.Toplevel()
        self.ventana_quicksort.title("MR | QUICKSORT")
        self.ventana_quicksort.geometry("850x478+580+190")
        self.fondo_quicksort = tk.PhotoImage(file=os.path.join(os.path.dirname(__file__), "programas.gif"))
        self.img_quicksort = tk.Label(self.ventana_quicksort, image=self.fondo_quicksort)
        self.img_quicksort.pack()
        self.msj21 = tk.Label(self.ventana_quicksort, text="INGRESA LOS DATOS SEPARADOS POR COMA( , ): ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj21.place(x=200, y=5)
        self.entry21 = tk.Entry(self.ventana_quicksort)
        self.entry21.place(x=200, y=35)
        self.msj1 = tk.Label(self.ventana_quicksort, text="RESULTADOS: ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj1.place(x=300, y=75)
        self.resultado=tk.Label(self.ventana_quicksort, text="", font=("Impact", 12))
        self.resultado.place(x=60, y=115)
        self.boton6 = ttk.Button(self.ventana_quicksort, text="ACEPTAR", style="Redondo.TButton", command=self.aceptar)
        self.boton6.place(x=125, y=330)
        self.boton1 = ttk.Button(self.ventana_quicksort, text="CERRAR", style="Redondo.TButton", command=self.regresar)
        self.boton1.place(x=325, y=380)
        self.boton61 = ttk.Button(self.ventana_quicksort, text="BORRAR", style="Redondo.TButton", command=self.borrar)
        self.boton61.place(x=525, y=330)

    def regresar(self):
        self.ventana.deiconify()
        self.ventana_quicksort.destroy()
    def borrar(self):
        self.resultado.config(text="")

    def aceptar(self):
        datos_ingresados = self.entry21.get()
        arreglo = [int(num) for num in datos_ingresados.split(",")]

        pasadas = [0]
        comparaciones = [0]
        movimientos = [0]
        start_time = time.time()

        self.quicksort_recursive(arreglo, 0, len(arreglo) - 1, pasadas, comparaciones, movimientos)
        end_time = time.time()

        resultado = f"Pasadas: {pasadas[0]}\n"
        resultado += f"Comparaciones: {comparaciones[0]}\n"
        resultado += f"Movimientos: {movimientos[0]}\n"
        resultado += f"Tiempo de ejecucion: {end_time - start_time:.5f} segundos"
        resultado += f"\nArreglo Ordenado: {arreglo}"
        self.resultado.config(text=resultado)
    

    def quicksort_recursive(self, arr, low, high, pasadas, comparaciones, movimientos):
        if low < high:
            pivot_index = self.partition(arr, low, high, pasadas, comparaciones, movimientos)
            self.quicksort_recursive(arr, low, pivot_index - 1, pasadas, comparaciones, movimientos)
            self.quicksort_recursive(arr, pivot_index + 1, high, pasadas, comparaciones, movimientos)

    def partition(self, arr, low, high, pasadas, comparaciones, movimientos):
        pivot = arr[low]
        left = low + 1
        right = high
        done = False
        while not done:
            while left <= right and arr[left] <= pivot:
                left += 1
                comparaciones[0] += 1
            while arr[right] >= pivot and right >= left:
                right -= 1
                comparaciones[0] += 1
            if right < left:
                done = True
            else:
                arr[left], arr[right] = arr[right], arr[left]
                movimientos[0] += 1

        arr[low], arr[right] = arr[right], arr[low]
        movimientos[0] += 1
        pasadas[0] += 1 
        return right

    def metodo_shellsort(self):
        self.ventana_shellsort = tk.Toplevel()
        self.ventana_shellsort.title("MR | SHELLSORT")
        self.ventana_shellsort.geometry("850x478+580+190")
        self.fondo_shellsort = tk.PhotoImage(file=os.path.join(os.path.dirname(__file__), "programas.gif"))
        self.img_shellsort = tk.Label(self.ventana_shellsort, image=self.fondo_shellsort)
        self.img_shellsort.pack()
        self.msj211 = tk.Label(self.ventana_shellsort, text="INGRESA LOS DATOS SEPARADOS POR COMA( , ): ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj211.place(x=200, y=5)
        self.entry211 = tk.Entry(self.ventana_shellsort)
        self.entry211.place(x=200, y=35)
        self.msj14 = tk.Label(self.ventana_shellsort, text="RESULTADOS: ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj14.place(x=300, y=75)
        self.resultado=tk.Label(self.ventana_shellsort, text="", font=("Impact", 12))
        self.resultado.place(x=60, y=115)
        self.boton46 = ttk.Button(self.ventana_shellsort, text="ACEPTAR", style="Redondo.TButton", command=self.aceptars)
        self.boton46.place(x=125, y=330)
        self.boton41 = ttk.Button(self.ventana_shellsort, text="CERRAR", style="Redondo.TButton", command=self.regresars)
        self.boton41.place(x=325, y=380)
        self.boton641 = ttk.Button(self.ventana_shellsort, text="BORRAR", style="Redondo.TButton", command=self.borrars)
        self.boton641.place(x=525, y=330)

    def regresars(self):
        self.ventana.deiconify()
        self.ventana_shellsort.destroy()
    def borrars(self):
        self.resultado.config(text="")

    def aceptars(self):
        datos_ingresados = self.entry211.get()
        arreglo = [int(num) for num in datos_ingresados.split(",")]

        pasadas = [0]
        comparaciones = [0]
        movimientos = [0]
        start_time = time.time()

        pasadas[0], comparaciones[0], movimientos[0] = self.ShellSort(arreglo)
        
        end_time = time.time()

        resultado = f"Pasadas: {pasadas[0]}\n"
        resultado += f"Comparaciones: {comparaciones[0]}\n"
        resultado += f"Movimientos: {movimientos[0]}\n"
        resultado += f"Tiempo de ejecucion: {end_time - start_time:.5f} segundos"
        resultado += f"\nArreglo Ordenado: {arreglo}"
        self.resultado.config(text=resultado)

    def ShellSort(self, A):
        N = len(A)
        INT = N + 1
        pasadas = [0]
        comparaciones = [0]
        movimientos = [0]
        while INT > 1:
            INT = INT // 2
            BAND = True
            while BAND:
                BAND = False
                I = 0
                while (I + INT) < N:
                    comparaciones[0] += 1
                    if A[I] > A[I + INT]:
                        AUX = A[I]
                        A[I] = A[I + INT]
                        A[I + INT] = AUX
                        BAND = True
                        movimientos[0] += 1
                    I += 1
                pasadas[0] += 1
        return pasadas[0], comparaciones[0], movimientos[0]





    def metodo_radix(self):
        self.ventana_radix = tk.Toplevel()
        self.ventana_radix.title("MR | RADIX")
        self.ventana_radix.geometry("850x478+580+190")
        self.fondo_radix = tk.PhotoImage(file=os.path.join(os.path.dirname(__file__), "programas.gif"))
        self.img_radix = tk.Label(self.ventana_radix, image=self.fondo_radix)
        self.img_radix.pack()
        self.msj2111 = tk.Label(self.ventana_radix, text="INGRESA LOS DATOS SEPARADOS POR COMA( , ): ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj2111.place(x=200, y=5)
        self.entry2211 = tk.Entry(self.ventana_radix)
        self.entry2211.place(x=200, y=35)
        self.msj114 = tk.Label(self.ventana_radix, text="RESULTADOS: ", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj114.place(x=300, y=75)
        self.resultado=tk.Label(self.ventana_radix, text="", font=("Impact", 12))
        self.resultado.place(x=60, y=115)
        self.boton146 = ttk.Button(self.ventana_radix, text="ACEPTAR", style="Redondo.TButton", command=self.aceptarr)
        self.boton146.place(x=125, y=330)
        self.boton141 = ttk.Button(self.ventana_radix, text="CERRAR", style="Redondo.TButton", command=self.regresarr)
        self.boton141.place(x=325, y=380)
        self.boton1641 = ttk.Button(self.ventana_radix, text="BORRAR", style="Redondo.TButton", command=self.borrarr)
        self.boton1641.place(x=525, y=330)

    def regresarr(self):
        self.ventana.deiconify()
        self.ventana_radix.destroy()
    def borrarr(self):
        self.resultado.config(text="")

    def aceptarr(self):
        datos_ingresados = self.entry2211.get()
        arreglo = [int(num) for num in datos_ingresados.split(",")]

        def get_digit(num, digit):
            return (num // 10**digit) % 10

        def get_max_digit_count(arreglo):
            if not arreglo:
                return 0
            max_num = max(arreglo)
            return int(math.log10(max_num) + 1)

        numero_digitos = get_max_digit_count(arreglo)
        pasadas = 0
        start_time = time.time()

        for digit in range(numero_digitos):
            buckets = [[] for _ in range(10)]
            for num in arreglo:
                bucket_index = get_digit(num, digit)
                buckets[bucket_index].append(num)
            arreglo = [num for bucket in buckets for num in bucket]
            pasadas += 1

        end_time = time.time()

        resultado = f"Pasadas: {pasadas}\n"
        resultado += f"Tiempo de ejecución: {end_time - start_time:.5f} segundos"
        resultado += f"\nArreglo Ordenado: {arreglo}"
        self.resultado.config(text=resultado)









    def bu_menor(self):
        def regresar():
            self.ventana.deiconify()
            self.ventana_bumenor.destroy()

        def aceptar():
            self.tamaño_arreglo=int(self.entry1.get())
            self.resultado.config(text="")
            self.entry1.config(state=tk.DISABLED)
            self.entry3.config(state=tk.NORMAL)

        def ordenar():
            if hasattr(self, 'tamaño_arreglo'):
                datos=self.entry3.get().split(',')
                arreglo=[]
                if len(datos) != self.tamaño_arreglo:
                    self.resultado.config(text="Ingresa la cantidad correcta de datos")
                    return
                for dato in datos:
                    try:
                        valor=int(dato.strip())
                        arreglo.append(valor)
                    except ValueError:
                        self.resultado.config(text="Ingresa datos validos")
                        return
                pasadas=0
                comparaciones=0
                movimientos=0
                for i in range(1, self.tamaño_arreglo):
                    for j in range(self.tamaño_arreglo - 1, i - 1, -1):
                        comparaciones += 1
                        if arreglo[j - 1] > arreglo[j]:
                            arreglo[j - 1], arreglo[j] = arreglo[j], arreglo[j - 1]
                            movimientos += 1
                    pasadas += 1

                resultado = f"Arreglo Ordenado: {arreglo}\n"
                resultado += f"Numero de Pasadas: {pasadas}\n"
                resultado += f"Numero de Comparaciones: {comparaciones}\n"
                resultado += f"Numero de Movimientos: {movimientos}"

                self.resultado.config(text=resultado)
            else:
                self.resultado.config(text="Ingresa primero el tamaño del arreglo")

        self.ventana_bumenor=tk.Toplevel()
        self.ventana_bumenor.title("MR | BURBUJA MENOR")
        self.ventana_bumenor.geometry("850x478+580+190")

        self.fondo_bumenor=tk.PhotoImage(file=os.path.join(os.path.dirname(__file__), "programas.gif"))
        self.img_bumenor=tk.Label(self.ventana_bumenor, image=self.fondo_bumenor)
        self.img_bumenor.pack()

        self.msj1=tk.Label(self.ventana_bumenor, text="INGRESA EL TAMAÑO DEL ARREGLO:", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj1.place(x=200, y=15)
        self.entry1=tk.Entry(self.ventana_bumenor)
        self.entry1.place(x=200, y=45)

        self.msj3=tk.Label(self.ventana_bumenor, text="INGRESA LOS DATOS SEPARADOS POR COMA:", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj3.place(x=200, y=65)
        self.entry3=tk.Entry(self.ventana_bumenor, state=tk.DISABLED)
        self.entry3.place(x=200, y=95)

        self.boton1=ttk.Button(self.ventana_bumenor, text="CERRAR", style="Redondo.TButton", command=regresar)
        self.boton1.place(x=325, y=380)
        self.boton6=ttk.Button(self.ventana_bumenor, text="ACEPTAR", style="Redondo.TButton", command=aceptar)
        self.boton6.place(x=225, y=330)
        self.boton7=ttk.Button(self.ventana_bumenor, text="ORDENAR", style="Redondo.TButton", command=ordenar)
        self.boton7.place(x=425, y=330)

        self.resultado=tk.Label(self.ventana_bumenor, text="", font=("Impact", 12))
        self.resultado.place(x=100, y=200)




    def bu_mayor(self):
        def regresar():
            self.ventana.deiconify()
            self.ventana_bumayor.destroy()

        def aceptar():
            self.tamaño_arreglo=int(self.entry1.get())
            self.resultado.config(text="")
            self.entry1.config(state=tk.DISABLED)
            self.entry3.config(state=tk.NORMAL)

        def ordenar():
            if hasattr(self, 'tamaño_arreglo'):
                datos=self.entry3.get().split(',')
                arreglo=[]
                if len(datos) != self.tamaño_arreglo:
                    self.resultado.config(text="Ingresa la cantidad correcta de datos")
                    return
                
                for dato in datos:
                    try:
                        valor=int(dato.strip())
                        arreglo.append(valor)
                    except ValueError:
                        self.resultado.config(text="Ingresa datos validos")
                        return
                movimientos=0
                for I in range(self.tamaño_arreglo - 1, 0, -1):
                    for J in range(1, I + 1):
                        if arreglo[J - 1] > arreglo[J]:
                            AUX=arreglo[J - 1]
                            arreglo[J - 1]=arreglo[J]
                            arreglo[J]=AUX
                            movimientos+=1

                resultado = f"Arreglo Ordenado: {arreglo}\n"
                resultado += f"Numero de Pasadas: {self.tamaño_arreglo - 1}\n"
                resultado += f"Numero de Comparaciones: {(self.tamaño_arreglo - 1) * (self.tamaño_arreglo) // 2}\n"
                resultado += f"Numero de Movimientos: {movimientos}"

                self.resultado.config(text=resultado)
            else:
                self.resultado.config(text="Ingresa primero el tamaño del arreglo")

        self.ventana_bumayor=tk.Toplevel()
        self.ventana_bumayor.title("MR | BURBUJA MAYOR")
        self.ventana_bumayor.geometry("850x478+580+190")

        self.fondo_bumayor=tk.PhotoImage(file=os.path.join(os.path.dirname(__file__), "programas.gif"))
        self.img_bumayor=tk.Label(self.ventana_bumayor, image=self.fondo_bumayor)
        self.img_bumayor.pack()

        self.msj1=tk.Label(self.ventana_bumayor, text="INGRESA EL TAMAÑO DEL ARREGLO:", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj1.place(x=200, y=15)
        self.entry1=tk.Entry(self.ventana_bumayor)
        self.entry1.place(x=200, y=45)

        self.msj3=tk.Label(self.ventana_bumayor, text="INGRESA LOS DATOS SEPARADOS POR COMA:", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj3.place(x=200, y=65)
        self.entry3=tk.Entry(self.ventana_bumayor, state=tk.DISABLED)
        self.entry3.place(x=200, y=95)

        self.boton1=ttk.Button(self.ventana_bumayor, text="CERRAR", style="Redondo.TButton", command=regresar)
        self.boton1.place(x=325, y=380)
        self.boton6=ttk.Button(self.ventana_bumayor, text="ACEPTAR", style="Redondo.TButton", command=aceptar)
        self.boton6.place(x=225, y=330)
        self.boton7=ttk.Button(self.ventana_bumayor, text="ORDENAR", style="Redondo.TButton", command=ordenar)
        self.boton7.place(x=425, y=330)

        self.resultado=tk.Label(self.ventana_bumayor, text="", font=("Impact", 12))
        self.resultado.place(x=100, y=200)





    def bu_señal(self):
        def regresar():
            self.ventana.deiconify()
            self.ventana_buseñal.destroy()

        def aceptar():
            self.tamaño_arreglo = int(self.entry1.get())
            self.resultado.config(text="")
            self.entry1.config(state=tk.DISABLED)
            self.entry3.config(state=tk.NORMAL)

        def ordenar():
            def burbuja_con_senal(arreglo):
                movimientos = 0
                comparaciones = 0
                n = len(arreglo)

                i = 0
                band = False

                while i < n - 1 and not band:
                    band = True
                    for j in range(0, n - i - 1):
                        comparaciones += 1
                        if arreglo[j] > arreglo[j + 1]:
                            movimientos += 1
                            arreglo[j], arreglo[j + 1] = arreglo[j + 1], arreglo[j]
                            band = False
                    i += 1

                return arreglo, i, comparaciones, movimientos

            if self.tamaño_arreglo is not None:
                datos = self.entry3.get().split(',')
                if len(datos) != self.tamaño_arreglo:
                    self.resultado.config(text="Cantidad de datos incorrecta")
                    return

                try:
                    arreglo = [int(dato) for dato in datos]
                except ValueError:
                    self.resultado.config(text="Ingresa datos válidos")
                    return

                arreglo_ordenado, pasadas, comparaciones, movimientos = burbuja_con_senal(arreglo)

                resultado_text = f"Arreglo ordenado: \n{', '.join(map(str, arreglo_ordenado))}"
                resultado_text += f"\nNumero de pasadas: {pasadas}"
                resultado_text += f"\nNumero de comparaciones: {comparaciones}"
                resultado_text += f"\nNumero de movimientos: {movimientos}"

                self.resultado.config(text=resultado_text)

            else:
                self.resultado.config(text="Ingresa primero el tamaño del arreglo")


        self.ventana_buseñal = tk.Toplevel()
        self.ventana_buseñal.title("MR | BURBUJA SEÑAL")
        self.ventana_buseñal.geometry("850x478+580+190")

        self.fondo_buseñal = tk.PhotoImage(file=os.path.join(os.path.dirname(__file__), "programas.gif"))
        self.img_buseñal = tk.Label(self.ventana_buseñal, image=self.fondo_buseñal)
        self.img_buseñal.pack()

        self.msj1 = tk.Label(self.ventana_buseñal, text="INGRESA EL TAMAÑO DEL ARREGLO:", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj1.place(x=200, y=15)
        self.entry1 = tk.Entry(self.ventana_buseñal)
        self.entry1.place(x=200, y=45)

        self.msj3 = tk.Label(self.ventana_buseñal, text="INGRESA LOS DATOS SEPARADOS POR COMA:", font=("Impact", 14), foreground="#000000", bg="#decf2f")
        self.msj3.place(x=200, y=65)
        self.entry3 = tk.Entry(self.ventana_buseñal, state=tk.DISABLED)
        self.entry3.place(x=200, y=95)

        self.boton1 = ttk.Button(self.ventana_buseñal, text="CERRAR", style="Redondo.TButton", command=regresar)
        self.boton1.place(x=325, y=380)
        self.boton6 = ttk.Button(self.ventana_buseñal, text="ACEPTAR", style="Redondo.TButton", command=aceptar)
        self.boton6.place(x=225, y=330)
        self.boton7 = ttk.Button(self.ventana_buseñal, text="ORDENAR", style="Redondo.TButton", command=ordenar)
        self.boton7.place(x=425, y=330)
        self.resultado = tk.Label(self.ventana_buseñal, text="", font=("Impact", 12), justify=tk.LEFT)
        self.resultado.place(x=100, y=200)
