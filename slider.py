import tkinter as tk
from tkinter import *

root = tk.Tk()
root.title('Sliders')

vertical = Scale(root, from_=0, to=200)
vertical.pack()

root.mainloop()
