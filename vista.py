
import tkinter as tk
from tkinter import ttk, messagebox
import modelo
 
AZUL = "#1E56B4"
 
 
class App:
    def __init__(self, ventana):
        self.ventana = ventana
        ventana.title("Campaña de Vacunación de Mascotas")
        ventana.columnconfigure(0, weight=1)
        ventana.rowconfigure(3, weight=1)
        self.lista = modelo.cargar()
 
        tk.Label(ventana, text="Campaña de Vacunación de Mascotas", bg=AZUL, fg="white",
                 font=("Arial", 18, "bold"), pady=12).grid(row=0, column=0, sticky="we")
 

        marco = tk.LabelFrame(ventana, padx=15, pady=10)
        marco.grid(row=1, column=0, padx=15, pady=10, sticky="we")
        marco.columnconfigure(1, weight=1)
        marco.columnconfigure(3, weight=1)
 
        etiquetas = ["Nombre del Dueño", "Veterinario o Municipio", "Nombre de la Mascota", "Tipo de Mascota",
                     "Tipo de Vacuna", "Fecha de Vacunación (dd/mm/aaaa)", "Próxima Fecha (dd/mm/aaaa)"]
        posiciones = [(0, 0), (1, 0), (2, 0), (3, 0), (0, 2), (1, 2), (2, 2)]
        self.vars = [tk.StringVar() for e in etiquetas]
        for i, texto in enumerate(etiquetas):
            fila, col = posiciones[i]
            tk.Label(marco, text=texto + ":").grid(row=fila, column=col, sticky="w", padx=5, pady=5)
            if texto == "Tipo de Mascota":
                caja = ttk.Combobox(marco, textvariable=self.vars[i], values=["Perro", "Gato", "Otro"], state="readonly")
            elif texto == "Tipo de Vacuna":
                caja = ttk.Combobox(marco, textvariable=self.vars[i], values=["Antirrábica", "Parvovirus", "Triple Felina"], state="readonly")
            else:
                caja = tk.Entry(marco, textvariable=self.vars[i])
            caja.grid(row=fila, column=col + 1, sticky="we", padx=5, pady=5)
 
        botones = tk.Frame(ventana)
        botones.grid(row=2, column=0, pady=5)
        tk.Button(botones, text="Guardar", width=10, command=self.agregar).pack(side="left", padx=5)
        tk.Button(botones, text="Actualizar", width=10, command=self.actualizar).pack(side="left", padx=5)
        tk.Button(botones, text="Eliminar", width=10, command=self.eliminar).pack(side="left", padx=5)
        tk.Button(botones, text="Limpiar", width=10, command=self.limpiar).pack(side="left", padx=5)
        tk.Button(botones, text="Salir", width=10, command=ventana.destroy).pack(side="left", padx=5)
 
        registro = tk.LabelFrame(ventana, text="Registro de Vacunas", padx=10, pady=5)
        registro.grid(row=3, column=0, padx=15, pady=10, sticky="nsew")
        registro.columnconfigure(0, weight=1)
        registro.rowconfigure(1, weight=1)

        busqueda = tk.Frame(registro)
        busqueda.grid(row=0, column=0, columnspan=2, sticky="w", pady=5)
        tk.Label(busqueda, text="Buscar por dueño:").pack(side="left")
        self.txt_buscar = tk.Entry(busqueda, width=30)
        self.txt_buscar.pack(side="left", padx=10)
        tk.Button(busqueda, text="Buscar", command=self.buscar).pack(side="left")
 
        columnas = ("Dueño", "Veterinario/Municipio", "Mascota", "Tipo de Mascota",
                    "Vacuna", "Fecha Vacunación", "Próxima Vacuna")
        self.tabla = ttk.Treeview(registro, columns=columnas, show="headings", height=6)
        for c in columnas:
            self.tabla.heading(c, text=c)
            self.tabla.column(c, width=110)
        self.tabla.grid(row=1, column=0, sticky="nsew")
        scroll = ttk.Scrollbar(registro, orient="vertical", command=self.tabla.yview)
        self.tabla.configure(yscrollcommand=scroll.set)
        scroll.grid(row=1, column=1, sticky="ns")
        self.tabla.bind("<<TreeviewSelect>>", self.seleccionar)
 
        self.reco = tk.StringVar()
        tk.Label(ventana, textvariable=self.reco, fg="blue").grid(row=4, column=0, pady=(0, 10))
        self.mostrar()
 
    def datos(self):
        return [v.get().strip() for v in self.vars]
 
    def terminar(self, mensaje):
        try:
            modelo.guardar(self.lista)
        except OSError:
            messagebox.showerror("Error", "No se pudo guardar el archivo")
            return
        self.mostrar()
        self.limpiar()
        messagebox.showinfo("Aviso", mensaje)
 
    def agregar(self):
        d = self.datos()
        error = modelo.validar(d)
        if error:
            messagebox.showwarning("Aviso", error)
            return
        m = modelo.crear(d)
        self.lista.append(m)
        self.terminar("Registro guardado\n" + m.recomendacion())
 
    def mostrar(self, filas=None):
        self.tabla.delete(*self.tabla.get_children())
        for m in (self.lista if filas is None else filas):
            self.tabla.insert("", "end", iid=str(self.lista.index(m)), values=m.datos())
 
    def seleccionar(self, evento):
        sel = self.tabla.selection()
        if not sel:
            return
        m = self.lista[int(sel[0])]
        for v, valor in zip(self.vars, m.datos()):
            v.set(valor)
        self.reco.set(m.recomendacion())
 
    def actualizar(self):
        sel = self.tabla.selection()
        if not sel:
            messagebox.showwarning("Aviso", "Seleccione una fila")
            return
        d = self.datos()
        error = modelo.validar(d)
        if error:
            messagebox.showwarning("Aviso", error)
            return
        self.lista[int(sel[0])] = modelo.crear(d)
        self.terminar("Registro actualizado")
 
    def eliminar(self):
        sel = self.tabla.selection()
        if not sel:
            messagebox.showwarning("Aviso", "Seleccione una fila")
            return
        if messagebox.askyesno("Confirmar", "¿Eliminar el registro?"):
            self.lista.pop(int(sel[0]))
            self.terminar("Registro eliminado")
 
    def buscar(self):
        texto = self.txt_buscar.get().lower()
        self.mostrar([m for m in self.lista if texto in m.dueno.lower()])
 
    def limpiar(self):
        for v in self.vars:
            v.set("")
        self.reco.set("")
