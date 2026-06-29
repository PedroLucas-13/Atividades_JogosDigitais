from tkinter import *
from tkinter import ttk, messagebox


class CaixaSupermercado:

    def __init__(self):
        self.root = Tk()
        self.root.title("Caixa de Supermercado")
        self.root.geometry("1000x600")
        self.root.configure(bg="#f0f0f0")

        self.total = 0.0

        self.tela()
        self.root.mainloop()

    def tela(self):

        Label(self.root, text="Produto",
              font=("Arial", 12, "bold")).place(x=20, y=20)

        self.produto = Entry(self.root)
        self.produto.place(x=20, y=50, width=250)

        Label(self.root, text="Preço (R$)",
              font=("Arial", 12, "bold")).place(x=300, y=20)

        self.preco = Entry(self.root)
        self.preco.place(x=300, y=50, width=120)

        Label(self.root, text="Quantidade",
              font=("Arial", 12, "bold")).place(x=450, y=20)

        self.quantidade = Entry(self.root)
        self.quantidade.place(x=450, y=50, width=120)

        Button(
            self.root,
            text="Adicionar",
            bg="green",
            fg="white",
            command=self.adicionar_item
        ).place(x=600, y=45, width=120)

        Button(
            self.root,
            text="Remover",
            bg="red",
            fg="white",
            command=self.remover_item
        ).place(x=740, y=45, width=120)

        self.lista = ttk.Treeview(
            self.root,
            columns=("produto", "preco", "quantidade", "subtotal"),
            show="headings"
        )

        self.lista.heading("produto", text="Produto")
        self.lista.heading("preco", text="Preço")
        self.lista.heading("quantidade", text="Quantidade")
        self.lista.heading("subtotal", text="Subtotal")

        self.lista.column("produto", width=350)
        self.lista.column("preco", width=120)
        self.lista.column("quantidade", width=120)
        self.lista.column("subtotal", width=120)

        self.lista.place(x=20, y=120, width=940, height=300)

        Label(
            self.root,
            text="TOTAL R$",
            font=("Arial", 18, "bold")
        ).place(x=600, y=450)

        self.lbl_total = Label(
            self.root,
            text="0.00",
            font=("Arial", 18, "bold"),
            fg="blue"
        )

        self.lbl_total.place(x=760, y=450)

        Button(
            self.root,
            text="Finalizar Venda",
            bg="blue",
            fg="white",
            font=("Arial", 12, "bold"),
            command=self.finalizar_venda
        ).place(x=550, y=510, width=180, height=40)

        Button(
            self.root,
            text="Cancelar Venda",
            bg="orange",
            fg="black",
            font=("Arial", 12, "bold"),
            command=self.cancelar_venda
        ).place(x=760, y=510, width=180, height=40)

    def adicionar_item(self):

        try:
            produto = self.produto.get()
            preco = float(self.preco.get())
            quantidade = int(self.quantidade.get())

            subtotal = preco * quantidade

            self.lista.insert(
                "",
                END,
                values=(
                    produto,
                    f"R$ {preco:.2f}",
                    quantidade,
                    f"R$ {subtotal:.2f}"
                )
            )

            self.total += subtotal

            self.lbl_total.config(
                text=f"{self.total:.2f}"
            )

            self.produto.delete(0, END)
            self.preco.delete(0, END)
            self.quantidade.delete(0, END)

        except:
            messagebox.showerror(
                "Erro",
                "Preencha os campos corretamente."
            )

    def remover_item(self):

        selecionado = self.lista.selection()

        if not selecionado:
            return

        item = selecionado[0]

        valores = self.lista.item(item, "values")

        subtotal = float(
            valores[3]
            .replace("R$", "")
            .replace(",", ".")
            .strip()
        )

        self.total -= subtotal

        self.lbl_total.config(
            text=f"{self.total:.2f}"
        )

        self.lista.delete(item)

    def finalizar_venda(self):

        if self.total <= 0:
            messagebox.showwarning(
                "Aviso",
                "Nenhum item na venda."
            )
            return

        messagebox.showinfo(
            "Venda Finalizada",
            f"Valor total: R$ {self.total:.2f}"
        )

        self.cancelar_venda()

    def cancelar_venda(self):

        for item in self.lista.get_children():
            self.lista.delete(item)

        self.total = 0.0

        self.lbl_total.config(text="0.00")


CaixaSupermercado()