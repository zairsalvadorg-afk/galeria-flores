import tkinter as tk
from PIL import Image, ImageTk

# Crear ventana
ventana = tk.Tk()
ventana.title("Galería de Flores por Letra")

# Función para mostrar imagen según última letra
def mostrar_imagen():
    nombre = entry.get().strip().lower()
    if not nombre:
        label_resultado.config(text="Escribe tu nombre")
        return
    
    letras = "abcdefghijklmnopqrstuvwxyzñ"
    ultima_letra = nombre[-1]
    if ultima_letra not in letras:
        label_resultado.config(text="Última letra inválida")
        return
    
    index = letras.index(ultima_letra) + 1
    ruta = f"flores/{index}_flor.jpeg"
    
    try:
        img = Image.open(ruta)
        img = img.resize((300, 300))
        img_tk = ImageTk.PhotoImage(img)
        label_img.config(image=img_tk)
        label_img.image = img_tk
        label_resultado.config(text=f"Tu última letra es '{ultima_letra.upper()}'")
    except:
        label_resultado.config(text="No se encontró la imagen")

# Widgets
entry = tk.Entry(ventana, font=("Arial", 16))
entry.pack(pady=10)
boton = tk.Button(ventana, text="Mostrar Imagen", command=mostrar_imagen)
boton.pack(pady=10)
label_resultado = tk.Label(ventana, text="", font=("Arial", 16))
label_resultado.pack(pady=10)
label_img = tk.Label(ventana)
label_img.pack(pady=10)

ventana.mainloop()
