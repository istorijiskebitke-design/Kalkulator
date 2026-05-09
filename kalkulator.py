import tkinter as tk

# funkcija za klik na dugme
def klik(broj):
    trenutni = ekran.get()
    ekran.delete(0, tk.END)
    ekran.insert(0, trenutni + str(broj))

# funkcija za računanje
def izracunaj():
    try:
        rezultat = eval(ekran.get())
        ekran.delete(0, tk.END)
        ekran.insert(0, str(rezultat))
    except:
        ekran.delete(0, tk.END)
        ekran.insert(0, "Greška")

# funkcija za brisanje
def obrisi():
    ekran.delete(0, tk.END)

# glavni prozor
root = tk.Tk()
root.title("Kalkulator")

# ekran
ekran = tk.Entry(root, width=25, font=("Arial", 20), borderwidth=5)
ekran.grid(row=0, column=0, columnspan=4)

# dugmići
dugmad = [
    ('7',1,0), ('8',1,1), ('9',1,2), ('/',1,3),
    ('4',2,0), ('5',2,1), ('6',2,2), ('*',2,3),
    ('1',3,0), ('2',3,1), ('3',3,2), ('-',3,3),
    ('0',4,0), ('.',4,1), ('=',4,2), ('+',4,3),
]

for (tekst, r, c) in dugmad:
    if tekst == "=":
        dugme = tk.Button(root, text=tekst, width=5, height=2, command=izracunaj)
    else:
        dugme = tk.Button(root, text=tekst, width=5, height=2,
                          command=lambda t=tekst: klik(t))
    dugme.grid(row=r, column=c)

# dugme za brisanje
tk.Button(root, text="C", width=22, height=2, command=obrisi).grid(row=5, column=0, columnspan=4)

root.mainloop()
