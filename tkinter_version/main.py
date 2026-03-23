import tkinter as tk
import numpy as np
import random

# Constantes
x = 25
sano = 1
infectado = 2
inmune = 3
muerto = 4
vacio = 0
refugio = 5

# Variables globales
iteracionesInfectados = np.full((x, x), vacio)
tablero = np.full((x, x), vacio)
running = False

# Reglas editables
prob_infectar = 0.25  # Probabilidades para 1, 2, 3, 4 infectados
prob_morir = 0.25    # Probabilidades para 1, 2, 3, 4 sanos alrededor


# Actualización del tablero
def actualizar(tablero):
    global iteracionesInfectados
    nuevoTablero = np.copy(tablero)
    
    for i in range(x):
        for j in range(x):
            if tablero[i, j] == infectado:
                iteracionesInfectados[i, j] += 1
                if iteracionesInfectados[i, j] == 5:
                    nuevoTablero[i, j] = inmune
                    continue
            
            num_infectados = sum([
                tablero[i, (j-1)%x] == infectado,
                tablero[i, (j+1)%x] == infectado,
                tablero[(i-1)%x, j] == infectado,
                tablero[(i+1)%x, j] == infectado
            ])

            num_sanos = sum([
                tablero[i, (j-1)%x] == sano,
                tablero[i, (j+1)%x] == sano,
                tablero[(i-1)%x, j] == sano,
                tablero[(i+1)%x, j] == sano
            ])

            if tablero[i, j] == sano and num_infectados > 0:
                if random.random() < prob_infectar:
                    nuevoTablero[i, j] = infectado

            if tablero[i, j] == infectado and num_sanos > 0:
                if random.random() < prob_morir:
                    nuevoTablero[i, j] = muerto
            
            estado = tablero[i, j]
            prob = random.random()

            # MOVILIDAD DE LOS INFECTADOS E INMUNES
            if estado == infectado or estado == inmune:
                if 0 <= (j-1) < x and prob < 0.25 and tablero[i, j-1] == vacio and nuevoTablero[i, j-1] == vacio:
                    nuevoTablero[i, j] = vacio
                    nuevoTablero[i, j-1] = estado
                    if tablero[i, j] == infectado:
                       iteracionesInfectados[i, j-1] = iteracionesInfectados[i, j]
                       iteracionesInfectados[i, j] = 0
                if 0 <= (j+1) < x and 0.25 <= prob < 0.50 and tablero[i, j+1] == vacio and nuevoTablero[i, j+1] == vacio:
                    nuevoTablero[i, j] = vacio
                    nuevoTablero[i, j+1] = estado
                    if tablero[i, j] == infectado:
                       iteracionesInfectados[i, j+1] = iteracionesInfectados[i, j]
                       iteracionesInfectados[i, j] = 0
                if 0 <= (i-1) < x and 0.50 <= prob < 0.75 and tablero[i-1, j] == vacio and nuevoTablero[i-1, j] == vacio:
                    nuevoTablero[i, j] = vacio
                    nuevoTablero[i-1, j] = estado
                    if tablero[i, j] == infectado:
                       iteracionesInfectados[i-1, j] = iteracionesInfectados[i, j]
                       iteracionesInfectados[i, j] = 0
                if 0 <= (i+1) < x and 0.75 <= prob and tablero[i+1, j] == vacio and nuevoTablero[i+1, j] == vacio:
                    nuevoTablero[i, j] = vacio
                    nuevoTablero[i+1, j] = estado
                    if tablero[i, j] == infectado:
                       iteracionesInfectados[i+1, j] = iteracionesInfectados[i, j]
                       iteracionesInfectados[i, j] = 0            

            if estado == sano:
                if 0 <= (j-1) < x and prob < 0.25 and (tablero[i, j-1] == vacio or tablero[i, j-1] == refugio) and (nuevoTablero[i, j-1] == vacio or nuevoTablero[i, j-1] == refugio):
                    nuevoTablero[i, j] = vacio
                    nuevoTablero[i, j-1] = estado
                    if tablero[i, j] == infectado:
                       iteracionesInfectados[i, j-1] = iteracionesInfectados[i, j]
                       iteracionesInfectados[i, j] = 0
                if 0 <= (j+1) < x and 0.25 <= prob < 0.50 and (tablero[i, j+1] == vacio or tablero[i, j+1] == refugio) and (nuevoTablero[i, j+1] == vacio or nuevoTablero[i, j+1] == refugio):
                    nuevoTablero[i, j] = vacio
                    nuevoTablero[i, j+1] = estado
                    if tablero[i, j] == infectado:
                       iteracionesInfectados[i, j+1] = iteracionesInfectados[i, j]
                       iteracionesInfectados[i, j] = 0
                if 0 <= (i-1) < x and 0.50 <= prob < 0.75 and (tablero[i-1, j] == vacio or tablero[i-1, j] == refugio) and (nuevoTablero[i-1, j] == vacio or nuevoTablero[i-1, j] == refugio):
                    nuevoTablero[i, j] = vacio
                    nuevoTablero[i-1, j] = estado
                    if tablero[i, j] == infectado:
                       iteracionesInfectados[i-1, j] = iteracionesInfectados[i, j]
                       iteracionesInfectados[i, j] = 0
                if 0 <= (i+1) < x and 0.75 <= prob and (tablero[i+1, j] == vacio or tablero[i+1, j] == refugio) and (nuevoTablero[i+1, j] == vacio or nuevoTablero[i+1, j] == refugio):
                    nuevoTablero[i, j] = vacio
                    nuevoTablero[i+1, j] = estado
                    if tablero[i, j] == infectado:
                       iteracionesInfectados[i+1, j] = iteracionesInfectados[i, j]
                       iteracionesInfectados[i, j] = 0

            num_infectados = 0
            num_sanos = 0
   
    return nuevoTablero

# Interfaz gráfica
root = tk.Tk()
root.title("Simulación de Epidemia")
root.geometry("750x700")
root.resizable(0, 0)

# Tablero
frame_tablero = tk.Frame(root)
frame_tablero.grid(row=0, column=0, padx=10, pady=10)

botones = []

def click(i, j):
    global tablero
    tablero[i, j] = (tablero[i, j] + 1) % 6
    actualizar_celda(i, j)

def actualizar_celda(i, j):
    colores = {
        sano: 'white',
        infectado: 'red',
        inmune: 'blue',
        muerto: 'black',
        vacio: 'grey',
        refugio: 'yellow'
    }
    botones[i][j].config(bg=colores[tablero[i, j]])

for i in range(x):
    row = []
    for j in range(x):
        boton = tk.Button(frame_tablero, height=1, width=2, command=lambda i=i, j=j: click(i, j))
        boton.grid(row=i, column=j, sticky="nsew")
        row.append(boton)
    botones.append(row)

# Panel de control (en el lado derecho)
frame_controles = tk.Frame(root)
frame_controles.grid(row=0, column=1, padx=10, pady=10, sticky="ns")

def iniciar():
    global running
    running = True
    gui_update()

def parar():
    global running
    running = False

def step():
    global running
    if not running:
        gui_update()

def limpiar():
    global tablero
    parar()
    tablero = np.full((x, x), vacio)
    for i in range(x):
        for j in range(x):
            actualizar_celda(i, j)

def gui_update():
    global tablero
    tablero = actualizar(tablero)
    for i in range(x):
        for j in range(x):
            actualizar_celda(i, j)
    if running:
        root.after(200, gui_update)

# Botones (ubicados verticalmente en el panel de control)
tk.Button(frame_controles, text="INICIAR", command=iniciar).pack(side=tk.TOP, fill=tk.X, padx=5, pady=5)
tk.Button(frame_controles, text="PARAR", command=parar).pack(side=tk.TOP, fill=tk.X, padx=5, pady=5)
tk.Button(frame_controles, text="STEP", command=step).pack(side=tk.TOP, fill=tk.X, padx=5, pady=5)
tk.Button(frame_controles, text="LIMPIAR", command=limpiar).pack(side=tk.TOP, fill=tk.X, padx=5, pady=5)

# Selector de velocidad
speed_var = tk.StringVar(value="Normal")
speed_dict = {"Lento": 500, "Normal": 200, "Rápido": 100}
tk.OptionMenu(frame_controles, speed_var, *speed_dict.keys()).pack(side=tk.TOP, fill=tk.X, padx=5)

# Botón para editar reglas
def editar_reglas():
    def guardar():
        global prob_infectar, prob_morir
        prob_infectar = float(e1.get())
        prob_morir = float(e2.get())
        ventana.destroy()

    ventana = tk.Toplevel(root)
    ventana.title("Editar Reglas")
   

    tk.Label(ventana, text="Prob. de infección:").pack(padx=10, pady=5)
    e1 = tk.Entry(ventana); e1.insert(0, prob_infectar); e1.pack(padx=10, pady=5)

    tk.Label(ventana, text="Prob. de muerte:").pack(padx=10, pady=5)
    e2 = tk.Entry(ventana); e2.insert(0, prob_morir); e2.pack(padx=10, pady=5)

    # Botón para guardar cambios
    tk.Button(ventana, text="Guardar", command=guardar).pack(pady=10)


tk.Button(frame_controles, text="Editar Reglas", command=editar_reglas).pack(side=tk.TOP, fill=tk.X, padx=5, pady=5)

root.mainloop()


