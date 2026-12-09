import tkinter as tk
from tkinter import ttk, messagebox
import modelo


class App:
    def __init__(self, ventana):
        ventana.title("Campaña de Vacunación de Mascotas")
        self.lista = modelo.cargar()

        etiquetas = ["Dueño", "Veterinario o Municipio", "Mascota", "Tipo de Mascota",
                     "Tipo de Vacuna", "Fecha (dd/mm/aaaa)", "Próxima fecha (dd/mm/aaaa)"]
        self.vars = [tk.StringVar() for e in etiquetas]
        for i, texto in enumerate(etiquetas):
            tk.Label(ventana, text=texto).grid(row=i, column=0, sticky="w")
            if texto == "Tipo de Mascota":
                caja = ttk.Combobox(ventana, textvariable=self.vars[i], values=["Perro", "Gato", "Otro"], state="readonly")
            elif texto == "Tipo de Vacuna":
                caja = ttk.Combobox(ventana, textvariable=self.vars[i], values=["Antirrábica", "Parvovirus", "Triple Felina"], state="readonly")
            else:
                caja = tk.Entry(ventana, textvariable=self.vars[i])
            caja.grid(row=i, column=1, columnspan=3, pady=3, sticky="we")

        # Botones
        tk.Button(ventana, text="Guardar", command=self.agregar).grid(row=7, column=0)
        tk.Button(ventana, text="Actualizar", command=self.actualizar).grid(row=7, column=1)
        tk.Button(ventana, text="Eliminar", command=self.eliminar).grid(row=7, column=2)
        tk.Button(ventana, text="Limpiar", command=self.limpiar).grid(row=7, column=3)

        # Búsqueda por dueño
        tk.Label(ventana, text="Buscar dueño").grid(row=8, column=0, sticky="w")
        self.txt_buscar = tk.Entry(ventana)
        self.txt_buscar.grid(row=8, column=1, columnspan=2, sticky="we", pady=3)
        tk.Button(ventana, text="Buscar", command=self.buscar).grid(row=8, column=3)

        columnas = ("Dueño", "Veterinario", "Mascota", "Tipo", "Vacuna", "Fecha", "Próxima")
        self.tabla = ttk.Treeview(ventana, columns=columnas, show="headings")
        for c in columnas:
            self.tabla.heading(c, text=c)
            self.tabla.column(c, width=110)
        self.tabla.grid(row=9, column=0, columnspan=4, padx=10, pady=10)
        self.tabla.bind("<<TreeviewSelect>>", self.seleccionar)

        self.reco = tk.StringVar()
        tk.Label(ventana, textvariable=self.reco, fg="blue").grid(row=10, column=0, columnspan=4)
        self.mostrar()

    def datos(self):
        return [v.get().strip() for v in self.vars]

    def terminar(self, mensaje):
        try:
            modelo.guardar(self.lista)
        except OSError:
            messagebox.showerror("Error", "No se pudo guardar el archivo")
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