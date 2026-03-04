import random
import tkinter as ventana
from tkinter import ttk
from carro import Carro
from parqueadero import parqueadero
from usuario import Usuario


# datos

puestos_disponibles = ["A-01", "B-05", "C-12", "A-03", "B-01"]
puestos_asignados = random.choice(puestos_disponibles)

registros = []

# zona funciones

def guardar_registro():
    datos = {
        "ID": entry_ID.get(),
        "sexo usuario": combo_sexo.get(),
        "nombre": entry_nombre.get(),
        "tipo_usuario": combo_tipo_usuario.get(),
        "color": entry_color2.get(),
        "marca": entry_marca2.get(),
        "placa": entry_placa2.get(),
        "fecha_entrada": entry_fecha_entrada3.get(),
        "puesto": entry_puesto3.get(),
        "hora_entrada": entry_hora_entrada3.get(),
        "hora_salida": entry_hora_salida3.get(),
        "estado": entry_estado3.get()
    }

    registros.append(datos)
    label_resultado.config(text="registro guardado")

def mostrar_registro():
    texto = "\n--- registros ---\n\n"
    for r in registros:
        texto += str(r) + "\n\n"
    label_resultado.config(text=texto)


# ventana

obj_ventana = ventana.Tk()
obj_ventana.geometry("800x850")
obj_ventana.config(bg="gray")
obj_ventana.resizable(True, True)
obj_ventana.title("parqueadero 🛑")


# seccion 1

titulo_ventana = ventana.Label(obj_ventana, text="usuario  🙍‍♂️🙍‍♀️",
                               font=("Arial", 12, "bold"),
                               bg="black",
                               fg="white",
                               padx=10,
                               pady=10)
titulo_ventana.pack(fill="x")


seccion1 = ventana.Frame(obj_ventana)
seccion1.config(bg="lightblue")
seccion1.pack(pady=1)


label_ID = ventana.Label(seccion1, text="ID usaurio:", bg="lightblue", font=("Arial", 10))
label_ID.grid(row=0, column=0, padx=10, pady=5)
entry_ID = ventana.Entry(seccion1, width=20)
entry_ID.grid(row=0, column=1, padx=10, pady=5)

label_sexo = ventana.Label(seccion1,text="sexo del uasuario:", bg="lightblue", font=("Arial", 10))
label_sexo.grid(row=1, column=0, padx=10, pady=5)
combo_sexo = ttk.Combobox(seccion1, values=["Masculino","Femenino"], state="readonly")
combo_sexo.grid(row=1, column=1, padx=10, pady=5)

label_nombre = ventana.Label(seccion1, text="nombre usuario:", bg="lightblue", font=("Arial", 10))
label_nombre.grid(row=2, column=0, padx=10, pady=5)
entry_nombre = ventana.Entry(seccion1, width=20)
entry_nombre.grid(row=2, column=1, padx=10, pady=5)

label_tipo_usuario = ventana.Label(seccion1, text="el tipo de usuario es:", bg="lightblue", font=("Arial", 10))
label_tipo_usuario.grid(row=3, column=0, padx=10, pady=5)
# selector de tipo de usuario
combo_tipo_usuario = ttk.Combobox(seccion1, values=["administrador", "cliente"], state="readonly")
combo_tipo_usuario.grid(row=3, column=1, padx=10, pady=5)


# seccion 2


titulo_ventana2 = ventana.Label(obj_ventana, text="carro 🚗",
                                font=("Arial", 12, "bold"),
                                bg="black",
                                fg="white",
                                padx=10,
                                pady=10)
titulo_ventana2.pack(fill="x")

seccion2 = ventana.Frame(obj_ventana)
seccion2.config(bg="lightblue")
seccion2.pack(pady=1)

label_color2 = ventana.Label(seccion2, text="color:", bg="lightblue", font=("Arial", 10))
label_color2.grid(row=1, column=0, padx=10, pady=5)
entry_color2 = ventana.Entry(seccion2, width=20)
entry_color2.grid(row=1, column=1, padx=10, pady=5)

label_marca2 = ventana.Label(seccion2, text="marca:", bg="lightblue", font=("Arial", 10))
label_marca2.grid(row=2, column=0, padx=10, pady=5)
entry_marca2 = ventana.Entry(seccion2, width=20)
entry_marca2.grid(row=2, column=1, padx=10, pady=5)

label_placa2 = ventana.Label(seccion2, text="placa:", bg="lightblue", font=("Arial", 10))
label_placa2.grid(row=3, column=0, padx=10, pady=5)
entry_placa2 = ventana.Entry(seccion2, width=20)
entry_placa2.grid(row=3, column=1, padx=10, pady=5)

# seccion 3

titulo_ventana3 = ventana.Label(obj_ventana, text="parqueadero 🛑🔊",
                                font=("Arial", 12, "bold"),
                                bg="black",
                                fg="white",
                                padx=10,
                                pady=10)
titulo_ventana3.pack(fill="x")

seccion3 = ventana.Frame(obj_ventana)
seccion3.config(bg="lightblue")
seccion3.pack(pady=1)

label_fecha_entrada3 = ventana.Label(seccion3, text="fecha de entrada:", bg="lightblue", font=("Arial", 10))
label_fecha_entrada3.grid(row=0, column=1, padx=10, pady=5)
entry_fecha_entrada3 = ventana.Entry(seccion3, width=20)
entry_fecha_entrada3.grid(row=0, column=2, padx=10, pady=5)

label_puesto3 = ventana.Label(seccion3, text="puesto:", bg="lightblue", font=("Arial", 10))
label_puesto3.grid(row=1, column=1, padx=10, pady=5)
entry_puesto3 = ventana.Entry(seccion3, width=20)
entry_puesto3.delete(0, ventana.END)
entry_puesto3.insert(0, puestos_asignados)
entry_puesto3.grid(row=1, column=2, padx=10, pady=5)

label_hora_entrada3 = ventana.Label(seccion3, text="hora de entrada:", bg="lightblue", font=("Arial", 10))
label_hora_entrada3.grid(row=2, column=1, padx=10, pady=5)
entry_hora_entrada3 = ventana.Entry(seccion3, width=20)
entry_hora_entrada3.grid(row=2, column=2, padx=10, pady=5)

label_hora_salida3 = ventana.Label(seccion3, text="hora de salida:", bg="lightblue", font=("Arial", 10))
label_hora_salida3.grid(row=3, column=1, padx=10, pady=5)
entry_hora_salida3 = ventana.Entry(seccion3, width=20)
entry_hora_salida3.grid(row=3, column=2, padx=10, pady=5)

label_estado3 = ventana.Label(seccion3, text="estado:", bg="lightblue", font=("Arial", 10))
label_estado3.grid(row=4, column=1, padx=10, pady=5)
entry_estado3 = ventana.Entry(seccion3, width=20)
entry_estado3.grid(row=4, column=2, padx=10, pady=5)


# Botones 

frame_boton = ventana.Frame(obj_ventana, bg="gray")
frame_boton.pack(pady=15)

ventana.Button(frame_boton, text="guardar registro",
               command=guardar_registro, bg="green", fg="white").grid(row=1, column=0, padx=15)

ventana.Button(frame_boton, text="mostrar registro",
               command=mostrar_registro, bg="blue", fg="white").grid(row=1, column=3, padx=15)


# zona resultado

label_resultado = ventana.Label(
    obj_ventana,
    text="",
    bg="gray",
    fg="black",
    justify="left",
    anchor="nw",
    font=("Arial", 10)
)

label_resultado.pack(pady=10, fill="both", expand=True)


# ejecucion de la ventana

obj_ventana.mainloop()

