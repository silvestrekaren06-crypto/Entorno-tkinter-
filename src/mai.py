import tkinter as tk
import os
from dotenv import load_dotenv

# cargar variables de entorno
load_dotenv()

APP_USER = os.getenv("APP_USER")
APP_PASSWORD = os.getenv("APP_PASSWORD")

# función 1: capturar credenciales
def capturar_credenciales():
    usuario = entrada_usuario.get()
    password = entrada_password.get()
    validar_credenciales(usuario, password)

# función 2: validar credenciales
def validar_credenciales(usuario, password):
    if usuario == APP_USER and password == APP_PASSWORD:
        mostrar_mensaje("Acceso correcto", "green")
    else:
        mostrar_mensaje("Usuario o contraseña incorrectos", "red")

# función 3: mostrar mensaje
def mostrar_mensaje(texto, color):
    etiqueta_resultado.config(text=texto, fg=color)

# ventana
ventana = tk.Tk()
ventana.title("Login")
ventana.geometry("300x200")

tk.Label(ventana, text="Usuario").pack()
entrada_usuario = tk.Entry(ventana)
entrada_usuario.pack()

tk.Label(ventana, text="Contraseña").pack()
entrada_password = tk.Entry(ventana, show="*")
entrada_password.pack()

tk.Button(ventana, text="Ingresar", command=capturar_credenciales).pack(pady=10)

etiqueta_resultado = tk.Label(ventana, text="")
etiqueta_resultado.pack()

ventana.mainloop()