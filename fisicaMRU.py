import tkinter as tk
from tkinter import ttk, messagebox
import time

# -----------------------------
# CONVERSIONES
# -----------------------------

def convertir_distancia(valor, unidad):
    if unidad == "km":
        return valor * 1000
    if unidad == "cm":
        return valor / 100
    return valor

def mostrar_distancia(d, unidad):
    if unidad == "km":
        return d / 1000
    if unidad == "cm":
        return d * 100
    return d

def convertir_velocidad(valor, unidad):
    if unidad == "km/h":
        return valor / 3.6
    return valor

def convertir_tiempo(valor, unidad):
    if unidad == "min":
        return valor * 60
    if unidad == "h":
        return valor * 3600
    return valor

# -----------------------------
# RESOLVER
# -----------------------------

def resolver():

    try:

        d = entrada_d.get()
        v = entrada_v.get()
        t = entrada_t.get()

        unidad_dist = unidad_d.get()
        unidad_vel = unidad_v.get()
        unidad_tiemp = unidad_t.get()

        d = float(d) if d != "" else None
        v = float(v) if v != "" else None
        t = float(t) if t != "" else None

        if d is not None:
            d = convertir_distancia(d, unidad_dist)

        if v is not None:
            v = convertir_velocidad(v, unidad_vel)

        if t is not None:
            t = convertir_tiempo(t, unidad_tiemp)

        if d is None and v is not None and t is not None:
            d = v * t

        elif v is None and d is not None and t is not None:
            v = d / t

        elif t is None and d is not None and v is not None:
            t = d / v

        else:
            messagebox.showerror("Error","Ingrese solo dos valores")
            return

        iniciar_animacion(d, v, t, unidad_dist, unidad_vel, unidad_tiemp)

    except:
        messagebox.showerror("Error","Datos inválidos")

# -----------------------------
# RESET
# -----------------------------

def reset():

    entrada_d.delete(0, tk.END)
    entrada_v.delete(0, tk.END)
    entrada_t.delete(0, tk.END)

    unidad_d.set("m")
    unidad_v.set("m/s")
    unidad_t.set("s")

    canvas.delete("all")

# -----------------------------
# ANIMACION
# -----------------------------

def iniciar_animacion(d, v, t_total, unidad_dist, unidad_vel, unidad_tiemp):

    canvas.delete("all")

    ancho = 900

    # cielo
    canvas.create_rectangle(0,0,ancho,200,fill="skyblue")

    # montañas
    canvas.create_polygon(0,200,200,80,400,200,fill="gray")
    canvas.create_polygon(300,200,500,90,700,200,fill="darkgray")

    # carretera
    canvas.create_rectangle(0,260,ancho,320,fill="black")

    # línea central
    for x in range(0,ancho,60):
        canvas.create_rectangle(x,288,x+30,292,fill="white")

    # árboles
    for x in range(100,ancho,180):
        canvas.create_rectangle(x,210,x+10,260,fill="brown")
        canvas.create_oval(x-15,180,x+25,220,fill="green")

    # línea de distancia
    canvas.create_line(100,340,800,340,width=3)

    # mostrar distancia total
    dist_mostrar = mostrar_distancia(d, unidad_dist)

    canvas.create_text(
        450,
        360,
        text=f"Distancia total: {dist_mostrar:.2f} {unidad_dist}",
        font=("Arial",12,"bold")
    )

    # carro
    carro = canvas.create_rectangle(80,255,150,290,fill="red")

    techo = canvas.create_polygon(
        90,255,
        105,235,
        130,235,
        145,255,
        fill="darkred"
    )

    rueda1 = canvas.create_oval(90,285,110,305,fill="gray20")
    rueda2 = canvas.create_oval(120,285,140,305,fill="gray20")

    centro1 = canvas.create_oval(97,292,103,298,fill="silver")
    centro2 = canvas.create_oval(127,292,133,298,fill="silver")

    # textos informativos
    txt_tiempo = canvas.create_text(100,30,font=("Arial",12),text="Tiempo: 0 s")

    # convertir velocidad a la unidad original si es km/h
    if unidad_vel == "km/h":
        vel_mostrar = v * 3.6
    else:
        vel_mostrar = v

    txt_vel = canvas.create_text(
    100,
    50,
    font=("Arial",12),
    text=f"Velocidad: {vel_mostrar:.2f} {unidad_vel}"
)

    txt_dist = canvas.create_text(
        100,
        70,
        font=("Arial",12),
        text=f"Distancia: 0 {unidad_dist}"
    )

    distancia_visual = 700
    escala = distancia_visual / max(d,1)

    inicio = time.perf_counter()

    duracion_animacion = 10
    factor_tiempo = t_total / duracion_animacion

    def mover():

        tiempo = (time.perf_counter() - inicio) * factor_tiempo

        if tiempo > t_total:
            tiempo = t_total

        distancia = v * tiempo

        x = 80 + distancia * escala

        canvas.coords(carro, x,255, x+70,290)

        canvas.coords(techo,
                      x+10,255,
                      x+25,235,
                      x+50,235,
                      x+65,255)

        canvas.coords(rueda1, x+10,285, x+30,305)
        canvas.coords(rueda2, x+40,285, x+60,305)

        canvas.coords(centro1, x+17,292, x+23,298)
        canvas.coords(centro2, x+47,292, x+53,298)

        distancia_mostrar = mostrar_distancia(distancia, unidad_dist)

        canvas.itemconfig(
            txt_dist,
            text=f"Distancia: {distancia_mostrar:.2f} {unidad_dist}"
        )

        canvas.itemconfig(
            txt_tiempo,
            text=f"Tiempo: {tiempo:.2f} s"
        )

        if tiempo < t_total:
            canvas.after(20, mover)

    mover()

# -----------------------------
# INTERFAZ
# -----------------------------

ventana = tk.Tk()
ventana.title("Simulador MRU")
ventana.geometry("950x600")

panel = tk.Frame(ventana)
panel.pack()

tk.Label(panel,text="Distancia").grid(row=0,column=0)

entrada_d=tk.Entry(panel,width=10)
entrada_d.grid(row=0,column=1)

unidad_d=ttk.Combobox(panel,values=["m","km","cm"],width=5)
unidad_d.set("m")
unidad_d.grid(row=0,column=2)

tk.Label(panel,text="Velocidad").grid(row=1,column=0)

entrada_v=tk.Entry(panel,width=10)
entrada_v.grid(row=1,column=1)

unidad_v=ttk.Combobox(panel,values=["m/s","km/h"],width=5)
unidad_v.set("m/s")
unidad_v.grid(row=1,column=2)

tk.Label(panel,text="Tiempo").grid(row=2,column=0)

entrada_t=tk.Entry(panel,width=10)
entrada_t.grid(row=2,column=1)

unidad_t=ttk.Combobox(panel,values=["s","min","h"],width=5)
unidad_t.set("s")
unidad_t.grid(row=2,column=2)

tk.Button(panel,text="Resolver y simular",command=resolver).grid(row=3,column=1,pady=10)
tk.Button(panel,text="Reset",command=reset).grid(row=3,column=2,pady=10)

canvas=tk.Canvas(ventana,width=900,height=400)
canvas.pack()

ventana.mainloop()