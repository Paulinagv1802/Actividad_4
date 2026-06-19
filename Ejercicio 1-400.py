import tkinter as tk
from tkinter import messagebox

class VentanaExcepciones(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Prueba Excepciones - Ejercicio 6.4")
        self.geometry("350x300")
        self.resizable(False, False)
        self.inicio()

    def inicio(self):
        tk.Label(self, text="Numerador:").place(x=30, y=30)
        self.ent_numerador = tk.Entry(self)
        self.ent_numerador.place(x=150, y=30)

        tk.Label(self, text="Denominador:").place(x=30, y=70)
        self.ent_denominador = tk.Entry(self)
        self.ent_denominador.place(x=150, y=70)

        tk.Label(self, text="Cociente:").place(x=30, y=110)
        self.ent_cociente = tk.Entry(self)
        self.ent_cociente.place(x=150, y=110)


        self.btn_calcular = tk.Button(self, text="Calcular", width=10,
                                      command=self.btn_calcular_action_performed)
        self.btn_calcular.place(x=60, y=170)

        self.btn_limpiar = tk.Button(self, text="Limpiar", width=10,
                                     command=self.btn_limpiar_action_performed)
        self.btn_limpiar.place(x=190, y=170)

    def btn_calcular_action_performed(self):
        self.ent_cociente.delete(0, tk.END)
        
        try:
            messagebox.showinfo("Atención", "Ingresando al primer try")
            
            num = float(self.ent_numerador.get())
            den = float(self.ent_denominador.get())
            resultado = num / den

            self.ent_cociente.insert(0, f"{resultado:.2f}")
            messagebox.showinfo("Atención", "Después de la división")

        except ZeroDivisionError:
            self.ent_cociente.insert(0, "Infinity")
            messagebox.showinfo("Atención", "Después de la división")
        except ValueError:
            messagebox.showerror("Error", "Ingrese valores numéricos válidos")
        finally:
            messagebox.showinfo("Atención", "Ingresando al primer finally")

            
        try:
            messagebox.showinfo("Atención", "Ingresando al segundo try")
            
            objeto = None
            objeto.metodo_inexistente() 
            
            messagebox.showinfo("Atención", "Imprimiendo objeto")
        except Exception:
            messagebox.showinfo("Atención", "Ocurrió una excepción")
        finally:
            messagebox.showinfo("Atención", "Ingresando al segundo finally")

    def btn_limpiar_action_performed(self):
        self.ent_numerador.delete(0, tk.END)
        self.ent_denominador.delete(0, tk.END)
        self.ent_cociente.delete(0, tk.END)

if __name__ == "__main__":
    app = VentanaExcepciones()
    app.mainloop()


    