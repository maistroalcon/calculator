import tkinter as tk

window = tk.Tk()
window.geometry("400x400")
window.title("Calculator")

screen = tk.Entry(window, font=("Arial", 24), justify="right")
screen.grid(row=0, column=0, columnspan=4, padx=10, pady=10, sticky="nsew")
#second row:
tk.Button(window, text="7", width=5, height=2).grid(row=1, column=0, sticky="nsew",padx=(10, 2), pady=5)
tk.Button(window, text="8", width=5, height=2).grid(row=1, column=1, sticky="nsew",padx=2, pady=5)
tk.Button(window, text="9", width=5, height=2).grid(row=1, column=2, sticky="nsew",padx=2, pady=5)
tk.Button(window, text="/", width=5, height=2).grid(row=1, column=3, sticky="nsew",padx=(10, 2), pady=5)
#  first row:
tk.Button(window, text="4", width=5, height=2).grid(row=2, column=0, sticky="nsew",padx=(10, 2), pady=5)
tk.Button(window, text="5", width=5, height=2).grid(row=2, column=1, sticky="nsew",padx=2, pady=5)
tk.Button(window, text="6", width=5, height=2).grid(row=2, column=2, sticky="nsew",padx=2, pady=5)
tk.Button(window, text="X", width=5, height=2).grid(row=2, column=3, sticky="nsew",padx=(10, 2), pady=5)
# thrid row:
tk.Button(window, text="1", width=5, height=2).grid(row=3, column=0, sticky="nsew",padx=(10, 2), pady=5)
tk.Button(window, text="2", width=5, height=2).grid(row=3, column=1, sticky="nsew",padx=2, pady=5)
tk.Button(window, text="3", width=5, height=2).grid(row=3, column=2, sticky="nsew",padx=2, pady=5)
tk.Button(window, text="-", width=5, height=2).grid(row=3, column=3, sticky="nsew",padx=(10, 2), pady=5)
#fourth row:
tk.Button(window, text="C", width=5, height=2).grid(row=4, column=0, sticky="nsew",padx=(10, 2), pady=5)
tk.Button(window, text="0", width=5, height=2).grid(row=4, column=1, sticky="nsew",padx=2, pady=5)
tk.Button(window, text="=", width=5, height=2).grid(row=4, column=2, sticky="nsew",padx=2, pady=5)
tk.Button(window, text="+", width=5, height=2).grid(row=4, column=3, sticky="nsew",padx=(10, 2), pady=5)
for col in range(4):
    window.grid_columnconfigure(col, weight=1)
window.resizable(False,False)
window.mainloop()