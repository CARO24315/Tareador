import tkinter as tk

# =========================================================
# TAREADOR - ORGANIZADOR DE TAREAS ESCOLARES
# Proyecto de Formación al Trabajo II - Instituto Parralense
# Integrantes: Carolina Aguilar e Ivana Díaz
#
# Qué hace: registra tareas (nombre, días restantes e importancia),
# las ordena de mayor a menor prioridad y las guarda en tareas.txt.
# Los comentarios que dicen "NUEVO" marcan lo que NO viene en
# la guía de la maestra; están explicados en el documento.
# =========================================================

# Aquí se guardan las tareas mientras el programa está abierto.
# Cada tarea es una lista con 4 datos:
# [peso, días_restantes, nombre, importancia]
# peso: 1 = Alto, 2 = Medio, 3 = Bajo
tareas = []

# Colores (azul claro, blanco y morado)
FONDO = "#ebf8ff"
MORADO = "#805ad5"
ROJO = "#c53030"
VERDE = "#2f855a"
AZUL = "#2b6cb0"

# Tipo de letra del PRD (Arial) para cuadros de texto, botones y botones de opción
LETRA = ("Arial", 10)


# ---------------------------------------------------------
# FUNCIONES (se ejecutan al presionar los botones)
# ---------------------------------------------------------
def agregar_tarea():
    nombre = caja_nombre.get().strip()
    dias = caja_dias.get().strip()
    peso = opcion.get()  # NUEVO: 1, 2 o 3 según el botón elegido (0 = ninguno)

    if nombre == "" or dias == "" or peso == 0:
        mensaje.config(text="Por favor llena todos los campos.", fg=ROJO)
    elif not dias.isdigit():  # NUEVO: .isdigit() revisa que sean solo números
        mensaje.config(text="Los días deben ser un número entero (ejemplo: 3).", fg=ROJO)
    elif "|" in nombre:
        mensaje.config(text="El nombre no puede llevar el símbolo |", fg=ROJO)
    else:
        if peso == 1:
            importancia = "Alto"
        elif peso == 2:
            importancia = "Medio"
        else:
            importancia = "Bajo"

        tareas.append([peso, int(dias), nombre, importancia])  # int() convierte el texto en número

        caja_nombre.delete(0, tk.END)
        caja_dias.delete(0, tk.END)
        opcion.set(0)  # NUEVO: .set(0) quita la selección de los botones de opción
        mensaje.config(text=f"Tarea agregada. Llevas {len(tareas)} tarea(s).", fg=VERDE)


def organizar_tareas():
    if len(tareas) == 0:
        mensaje.config(text="Todavía no hay tareas para organizar.", fg=ROJO)
    else:
        # .sort() compara primero el peso (1, 2, 3) y, si empatan,
        # los días restantes. Así quedan primero las más importantes
        # y, entre iguales, las que se entregan antes.
        tareas.sort()

        texto = ""
        numero = 1
        for tarea in tareas:
            linea = f"{numero}. {tarea[2]}  |  Importancia: {tarea[3]}  |  Faltan {tarea[1]} día(s)"
            if tarea[1] <= 2:
                linea = linea + "   ¡URGENTE!"
            texto = texto + linea + "\n"
            numero = numero + 1

        resultado.config(text=texto)
        mensaje.config(text="Tareas organizadas de mayor a menor prioridad.", fg=AZUL)


def guardar_tareas():
    if len(tareas) == 0:
        mensaje.config(text="No hay tareas para guardar.", fg=ROJO)
    else:
        tareas.sort()

        # Modo "w": crea el archivo (o lo reemplaza si ya existe).
        # Cada tarea va en una línea:  nombre|días|importancia
        archivo = open("tareas.txt", "w", encoding="utf-8")
        for tarea in tareas:
            archivo.write(f"{tarea[2]}|{tarea[1]}|{tarea[3]}\n")
        archivo.close()  # siempre se cierra el archivo al terminar

        mensaje.config(text="Tareas guardadas en el archivo tareas.txt", fg=VERDE)


def cargar_tareas():
    # Modo "a": si tareas.txt no existe lo crea vacío (así no da error
    # la primera vez). Si ya existe, no borra nada.
    archivo = open("tareas.txt", "a", encoding="utf-8")
    archivo.close()

    # Modo "r": leer el archivo línea por línea
    archivo = open("tareas.txt", "r", encoding="utf-8")
    for linea in archivo:
        partes = linea.strip().split("|")  # NUEVO: .split("|") separa la línea en partes
        if len(partes) == 3 and partes[1].isdigit():
            nombre = partes[0]
            dias = int(partes[1])
            importancia = partes[2]
            if importancia == "Alto":
                peso = 1
            elif importancia == "Medio":
                peso = 2
            else:
                peso = 3
            tareas.append([peso, dias, nombre, importancia])
    archivo.close()

    if len(tareas) > 0:
        organizar_tareas()  # muestra las tareas cargadas
        mensaje.config(text=f"Se cargaron {len(tareas)} tarea(s) guardadas en tareas.txt", fg=VERDE)


def limpiar_todo():
    tareas.clear()  # NUEVO: .clear() vacía la lista de tareas
    caja_nombre.delete(0, tk.END)
    caja_dias.delete(0, tk.END)
    opcion.set(0)
    resultado.config(text="")
    mensaje.config(text="Lista vacía.", fg="#4a5568")


# ---------------------------------------------------------
# INTERFAZ GRÁFICA
# ---------------------------------------------------------
ventana = tk.Tk()
ventana.title("Tareador")
ventana.geometry("680x580")
ventana.config(bg=FONDO)  # NUEVO: color de fondo de la ventana

# Título
titulo = tk.Label(ventana, text="Tareador", font=("Arial", 16, "bold"),
                  bg=FONDO, fg=MORADO)
titulo.pack(pady=(15, 2))

subtitulo = tk.Label(ventana, text="Registra tus tareas y descubre cuál hacer primero",
                     font=("Arial", 10), bg=FONDO)
subtitulo.pack(pady=(0, 10))

# Nombre de la tarea
etiqueta_nombre = tk.Label(ventana, text="Nombre de la tarea:", font=("Arial", 10), bg=FONDO)
etiqueta_nombre.pack(pady=(5, 2))
caja_nombre = tk.Entry(ventana, width=40, font=LETRA)
caja_nombre.pack(pady=2)

# Días restantes
etiqueta_dias = tk.Label(ventana, text="¿Cuántos días faltan para entregarla?",
                         font=("Arial", 10), bg=FONDO)
etiqueta_dias.pack(pady=(10, 2))
caja_dias = tk.Entry(ventana, width=10, font=LETRA)
caja_dias.pack(pady=2)

# Importancia: botones de opción (solo se puede elegir uno)
# NUEVO: tk.IntVar() es la variable que recuerda cuál botón está elegido
opcion = tk.IntVar()
opcion.set(0)  # empieza en 0 = ninguno elegido

etiqueta_importancia = tk.Label(ventana, text="Nivel de importancia:", font=("Arial", 10), bg=FONDO)
etiqueta_importancia.pack(pady=(10, 2))

frame_importancia = tk.Frame(ventana, bg=FONDO)  # Frame: caja para agrupar elementos
frame_importancia.pack(pady=2)

radio_alto = tk.Radiobutton(frame_importancia, text="Alto", variable=opcion, value=1,
                           bg=FONDO, font=LETRA)
radio_alto.pack(side="left", padx=8)
radio_medio = tk.Radiobutton(frame_importancia, text="Medio", variable=opcion, value=2,
                            bg=FONDO, font=LETRA)
radio_medio.pack(side="left", padx=8)
radio_bajo = tk.Radiobutton(frame_importancia, text="Bajo", variable=opcion, value=3,
                           bg=FONDO, font=LETRA)
radio_bajo.pack(side="left", padx=8)

# Botones
frame_botones = tk.Frame(ventana, bg=FONDO)
frame_botones.pack(pady=15)

boton_agregar = tk.Button(frame_botones, text="Agregar tarea", width=14,
                          bg=MORADO, fg="black", font=LETRA, command=agregar_tarea)
boton_agregar.pack(side="left", padx=6)

boton_organizar = tk.Button(frame_botones, text="Organizar", width=14,
                            bg=MORADO, fg="black", font=LETRA, command=organizar_tareas)
boton_organizar.pack(side="left", padx=6)

boton_guardar = tk.Button(frame_botones, text="Guardar en .txt", width=14,
                          bg=MORADO, fg="black", font=LETRA, command=guardar_tareas)
boton_guardar.pack(side="left", padx=6)

boton_limpiar = tk.Button(frame_botones, text="Limpiar todo", width=14,
                          font=LETRA, command=limpiar_todo)
boton_limpiar.pack(side="left", padx=6)

# Línea de mensajes (confirmaciones y errores)
mensaje = tk.Label(ventana, text="", font=("Arial", 10), bg=FONDO, wraplength=600)
mensaje.pack(pady=2)

# Sección de resultados
titulo_resultado = tk.Label(ventana, text="Tareas por prioridad:", font=("Arial", 11, "bold"),
                            bg=FONDO)
titulo_resultado.pack(pady=(10, 2))

# NUEVO: justify="left" alinea las líneas a la izquierda, anchor="nw" pega el
# texto arriba a la izquierda, relief="groove" dibuja el borde y height/width
# fijan el tamaño del cuadro.
resultado = tk.Label(ventana, text="", font=("Arial", 10), bg="white", justify="left",
                     anchor="nw", width=75, height=10, relief="groove", wraplength=600)
resultado.pack(pady=5)

# Al abrir el programa se cargan las tareas guardadas antes
cargar_tareas()

# Esto mantiene la ventana abierta (siempre va al final)
ventana.mainloop()
