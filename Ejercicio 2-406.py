import tkinter as tk
from tkinter import messagebox

class Vendedor:
    def __init__(self, nombre, apellidos):
        self.nombre = nombre
        self.apellidos = apellidos
        self.edad = 0

    def verificar_edad(self, edad):
        if edad < 18:
            raise ValueError("El vendedor debe ser mayor de 18 años.")
        
        if 0 <= edad < 120:
            self.edad = edad
        else:
            raise ValueError("La edad no puede ser negativa ni mayor a 120.")

class VentanaVendedor(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Gestión de Vendedor")
        self.geometry("350x250")
        self.resizable(False, False)
        self.inicio()

    def inicio(self):
        tk.Label(self, text="Nombre:").place(x=30, y=30)
        self.ent_nombre = tk.Entry(self)
        self.ent_nombre.place(x=150, y=30)

        tk.Label(self, text="Apellidos:").place(x=30, y=70)
        self.ent_apellidos = tk.Entry(self)
        self.ent_apellidos.place(x=150, y=70)

        tk.Label(self, text="Edad:").place(x=30, y=110)
        self.ent_edad = tk.Entry(self)
        self.ent_edad.place(x=150, y=110)

        self.btn_calcular = tk.Button(self, text="Calcular", width=10,
                                      command=self.action_performed_calcular)
        self.btn_calcular.place(x=60, y=170)

        self.btn_limpiar = tk.Button(self, text="Limpiar", width=10,
                                     command=self.action_performed_limpiar)
        self.btn_limpiar.place(x=190, y=170)

    def action_performed_calcular(self):
        try:
            nom = self.ent_nombre.get()
            ape = self.ent_apellidos.get()
            edad_str = self.ent_edad.get()
            
            if not nom or not ape or not edad_str:
                raise Exception("Todos los campos son obligatorios.")

            edad_input = int(edad_str)
            v = Vendedor(nom, ape)

            try:
                v.verificar_edad(edad_input)
                
                messagebox.showinfo("Éxito", f"Edad registrada con éxito: {edad_input}")
                messagebox.showinfo("Datos: Nombre", f"Nombre: {nom}")
                messagebox.showinfo("Datos: Apellidos", f"Apellidos: {ape}")
                messagebox.showinfo("Datos: Edad", f"Edad: {edad_input}")
                messagebox.showinfo("Éxito", f"Edad registrada con éxito: {edad_input}")

            except ValueError as e:
                messagebox.showwarning("Validación", str(e))
                messagebox.showinfo("Datos: Nombre", f"Nombre: {nom}")
                messagebox.showinfo("Datos: Apellidos", f"Apellidos: {ape}")
                messagebox.showinfo("Datos: Edad", f"Edad: {edad_input}")
    

        except Exception as e:
            messagebox.showerror("Error", f"Dato inválido: {e}")

    def action_performed_limpiar(self):
        self.ent_nombre.delete(0, tk.END)
        self.ent_apellidos.delete(0, tk.END)
        self.ent_edad.delete(0, tk.END)
        self.ent_nombre.focus_set()

if __name__ == "__main__":
    app = VentanaVendedor()
    app.mainloop()