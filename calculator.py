import tkinter as tk

window = tk.Tk()
window.geometry("400x300")
window.title("Calculator")

screen = tk.Entry(window, font=("Arial", 24), justify="right")
screen.grid(row=0, column=0, columnspan=4, padx=10, pady=10, sticky="nsew")

def button_click(value):
    if value == "=":
        try:
            result = eval(screen.get())
            screen.delete(0,tk.END)
            screen.insert(0,str(result))
        except Exception:
            screen.delete(0,tk.END)
            screen.insert(0,"Error")
    else:
        screen.insert(tk.END, value)

def clear_screen():
    screen.delete(0, tk.END)

def del_last_digit():
    current= screen.get()[:-1]
    screen.delete(0, tk.END)
    screen.insert(0,current)

def square():
    current1=int(screen.get())*int(screen.get())
    screen.delete(0,tk.END)
    screen.insert(0, current1)


# top row:
tk.Button(window,text="x2", width=5, height=2, command=square).grid(row=1, column=1, sticky="nsew", padx=2, pady=(2))
tk.Button(window, text=".", width=5, height=2, command=lambda:button_click(".")).grid(row=1, column=2, sticky="nsew", padx=2, pady=(2))
tk.Button(window, text="DEL", width=5, height=2,command=del_last_digit).grid(row=1,column=3, sticky="nsew", padx=(2,10), pady=2)
# first row:
tk.Button(window, text="7", width=5, height=2, command=lambda: button_click("7")).grid(row=2, column=0, sticky="nsew", padx=(10, 2), pady=2)
tk.Button(window, text="8", width=5, height=2, command=lambda: button_click("8")).grid(row=2,column=1, sticky="nsew", padx=2, pady=2)
tk.Button(window, text="9", width=5, height=2, command=lambda: button_click("9")).grid(row=2, column=2, sticky="nsew", padx=2, pady=2)
tk.Button(window, text="/", width=5, height=2,command=lambda: button_click("/")).grid(row=2,column=3, sticky="nsew", padx=(2,10), pady=2)

# second row:
tk.Button(window, text="4", width=5, height=2, command=lambda: button_click("4")).grid(row=3, column=0, sticky="nsew", padx=(10,2), pady=2)
tk.Button(window, text="5", width=5, height=2, command=lambda: button_click("5")).grid(row=3,column=1, sticky="nsew", padx=2, pady=2)
tk.Button(window, text="6", width=5, height=2,command=lambda: button_click("6")).grid(row=3, column=2, sticky="nsew", padx=2, pady=2)
tk.Button(window, text="X", width=5, height=2, command=lambda: button_click("*")).grid(row=3,column=3, sticky="nsew", padx=(2, 10), pady=2)

# third row:
tk.Button(window, text="1", width=5, height=2, command=lambda: button_click("1")).grid(row=4, column=0, sticky="nsew", padx=(10,2), pady=2)
tk.Button(window, text="2", width=5, height=2, command=lambda: button_click("2")).grid(row=4,column=1, sticky="nsew", padx=2, pady=2)
tk.Button(window, text="3", width=5, height=2,command=lambda: button_click("3")).grid(row=4, column=2, sticky="nsew", padx=2, pady=2)
tk.Button(window, text="-", width=5, height=2,command=lambda: button_click("-")).grid(row=4,column=3, sticky="nsew", padx=(2, 10), pady=2)

# fourth row:
tk.Button(window, text="C", width=5, height=2, command=clear_screen).grid(row=5, column=0, sticky="nsew", padx=(10, 2), pady=(2, 10))
tk.Button(window, text="0",width=5, height=2, command=lambda: button_click("0")).grid(row=5,column=1, sticky="nsew", padx=2, pady=(2, 10))
tk.Button(window, text="=", width=5, height=2, command=lambda: button_click("=")).grid(row=5, column=2, sticky="nsew", padx=2, pady=(2,10))
tk.Button(window, text="+",width=5, height=2, command=lambda: button_click("+")).grid(row=5,column=3, sticky="nsew", padx=(2, 10), pady=(2,10))

for col in range(4):
    window.grid_columnconfigure(col,weight=1)

window.resizable(False,True)
window.mainloop()
