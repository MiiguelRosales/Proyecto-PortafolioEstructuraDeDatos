from tkinter import messagebox
import pygame
import random

class Game:

    def juego_viborita(self):
        
        # Inicialización del juego
        pygame.init()

        # Dimensiones de la ventana del juego
        ancho_ventana = 640
        alto_ventana = 480

        # Colores
        color_fondo = (0, 0, 0)
        color_vibora = (0, 255, 0)
        color_comida = (255, 0, 0)

        # Tamaño de los bloques
        tamano_bloque = 20

        # Crear la ventana del juego
        ventana = pygame.display.set_mode((ancho_ventana, alto_ventana))
        pygame.display.set_caption("Juego de la Viborita")

        # Reloj del juego
        reloj = pygame.time.Clock()

        # Función para dibujar la vibora
        def dibujar_vibora(vibora):
            for segmento in vibora:
                pygame.draw.rect(ventana, color_vibora, (segmento[0], segmento[1], tamano_bloque, tamano_bloque))

        # Función para dibujar la comida
        def dibujar_comida(comida):
            pygame.draw.rect(ventana, color_comida, (comida[0], comida[1], tamano_bloque, tamano_bloque))

        # Función principal del juego
        def jugar_viborita():
            # Posición y dirección inicial de la vibora
            x_vibora = ancho_ventana // 2
            y_vibora = alto_ventana // 2
            dx_vibora = 0
            dy_vibora = 0

            # Lista de segmentos de la vibora
            vibora = []
            longitud_inicial = 1

            # Generar comida aleatoriamente
            x_comida = round(random.randrange(0, ancho_ventana - tamano_bloque) / tamano_bloque) * tamano_bloque
            y_comida = round(random.randrange(0, alto_ventana - tamano_bloque) / tamano_bloque) * tamano_bloque

            # Variable para controlar el fin del juego
            juego_terminado = False

            # Variable para controlar si la vibora ha alcanzado la comida
            comida_alcanzada = False

            # Bucle principal del juego
            while not juego_terminado:
                for evento in pygame.event.get():
                    if evento.type == pygame.QUIT:
                        juego_terminado = True
                    elif evento.type == pygame.KEYDOWN:
                        if evento.key == pygame.K_LEFT and dx_vibora != tamano_bloque:
                            dx_vibora = -tamano_bloque
                            dy_vibora = 0
                        elif evento.key == pygame.K_RIGHT and dx_vibora != -tamano_bloque:
                            dx_vibora = tamano_bloque
                            dy_vibora = 0
                        elif evento.key == pygame.K_UP and dy_vibora != tamano_bloque:
                            dx_vibora = 0
                            dy_vibora = -tamano_bloque
                        elif evento.key == pygame.K_DOWN and dy_vibora != -tamano_bloque:
                            dx_vibora = 0
                            dy_vibora = tamano_bloque

                # Mover la vibora
                x_vibora += dx_vibora
                y_vibora += dy_vibora

                # Verificar si la vibora ha alcanzado la comida
                if x_vibora == x_comida and y_vibora == y_comida:
                    comida_alcanzada = True
                    longitud_inicial += 1
                    x_comida = round(random.randrange(0, ancho_ventana - tamano_bloque) / tamano_bloque) * tamano_bloque
                    y_comida = round(random.randrange(0, alto_ventana - tamano_bloque) / tamano_bloque) * tamano_bloque

                # Verificar si la vibora ha chocado consigo misma o con los bordes de la ventana
                if x_vibora < 0 or x_vibora >= ancho_ventana or y_vibora < 0 or y_vibora >= alto_ventana:
                    juego_terminado = True
                for segmento in vibora[:-1]:
                    if segmento[0] == x_vibora and segmento[1] == y_vibora:
                        juego_terminado = True

                # Actualizar la ventana de juego
                ventana.fill(color_fondo)
                if not juego_terminado:
                    # Dibujar la comida
                    dibujar_comida((x_comida, y_comida))

                    # Actualizar la lista de segmentos de la vibora
                    vibora.append((x_vibora, y_vibora))
                    if len(vibora) > longitud_inicial:
                        del vibora[0]

                    # Dibujar la vibora
                    dibujar_vibora(vibora)

                # Actualizar la pantalla
                pygame.display.update()

                # Controlar la velocidad del juego
                reloj.tick(10)

            # Mostrar mensaje de fin de juego
            mensaje = "¡Has perdido! Puntuación: " + str(longitud_inicial - 1)
            pygame.display.set_caption("Juego de la Viborita - " + mensaje)
            messagebox.showinfo("Fin del Juego", mensaje)


        jugar_viborita()


        pygame.quit()

