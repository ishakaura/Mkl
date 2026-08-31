import tkinter as tk
from PIL import Image, ImageTk

window = tk.Tk()
window.title("Image Example")
window.geometry("500x500")

image = Image.open("photo.jpg")
image = image.resize((300, 300))

photo = ImageTk.PhotoImage(image)

label = tk.Label(window, image=photo)
label.pack()

window.mainloop()
