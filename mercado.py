from tkinter import *
from tkinter import ttk, messagebox
import sqlite3


class Supermercado:

    def __init__(self):
        self.root = Tk()
        self.root.title("Sistema de Supermercado")
        self.root.geometry("1100x650")
        self.root.configure(bg="#e6e6e6")

        self.criar_banco()
        self.criar_widgets()
        self.listar_produtos()

        self.root.mainloop()

    def criar_banco(self):
        self.conn = sqlite3.connect("supermercado.db")
        self.cursor = self.conn.cursor()

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS produtos(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            categoria TEXT NOT NULL,
            preco REAL NOT NULL,
            estoque INTEGER NOT NULL
        )
        """)

        self.conn.commit()

    def criar_widgets(self):

        frame1 = Frame(self.root, bg="lightgray", bd=3)
        frame1.place(relx=0.01, rely=0.01, relwidth=0.98, relheight=0.30)

        frame2 = Frame(self.root, bg="lightgray", bd=3)
        frame2.place(relx=0.01, rely=0.33, relwidth=0.98, relheight=0.66)

        Label(frame1, text="ID").place(relx=0.02, rely=0.10)
        self.id_entry = Entry(frame1)
        self.id_entry.place(relx=0.02, rely=0.25, relwidth=0.08)

        Label(frame1, text="Nome do Produto").place(relx=0.12, rely=0.10)
        self.nome_entry = Entry(frame1)
        self.nome_entry.place(relx=0.12, rely=0.25, relwidth=0.25)

        Label(frame1, text="Categoria").place(relx=0.40, rely=0.10)
        self.categoria_entry = Entry(frame1)
        self.categoria_entry.place(relx=0.40, rely=0.25, relwidth=0.18)

        Label(frame1, text="Preço").place(relx=0.60, rely=0.10)
        self.preco_entry = Entry(frame1)
        self.preco_entry.place(relx=0.60, rely=0.25, relwidth=0.10)

        Label(frame1, text="Estoque").place(relx=0.73, rely=0.10)
        self.estoque_entry = Entry(frame1)
        self.estoque_entry.place(relx=0.73, rely=0.25, relwidth=0.10)

        Button(
            frame1,
            text="Salvar",
            bg="green",
            fg="white",
            command=self.salvar_produto
        ).place(relx=0.05, rely=0.65, relwidth=0.12)

        Button(
            frame1,
            text="Buscar",
            bg="blue",
            fg="white",
            command=self.buscar_produto
        ).place(relx=0.20, rely=0.65, relwidth=0.12)

        Button(
            frame1,
            text="Alterar",
            bg="orange",
            fg="white",
            command=self.alterar_produto
        ).place(relx=0.35, rely=0.65, relwidth=0.12)

        Button(
            frame1,
            text="Excluir",
            bg="red",
            fg="white",
            command=self.excluir_produto
        ).place(relx=0.50, rely=0.65, relwidth=0.12)

        Button(
            frame1,
            text="Limpar",
            command=self.limpar_campos
        ).place(relx=0.65, rely=0.65, relwidth=0.12)

        Button(
            frame1,
            text="Atualizar Lista",
            command=self.listar_produtos
        ).place(relx=0.80, rely=0.65, relwidth=0.15)

        self.tree = ttk.Treeview(
            frame2,
            columns=("id", "nome", "categoria", "preco", "estoque"),
            show="headings"
        )

        self.tree.heading("id", text="ID")
        self.tree.heading("nome", text="Nome")
        self.tree.heading("categoria", text="Categoria")
        self.tree.heading("preco", text="Preço")
        self.tree.heading("estoque", text="Estoque")

        self.tree.column("id", width=60)
        self.tree.column("nome", width=300)
        self.tree.column("categoria", width=200)
        self.tree.column("preco", width=120)
        self.tree.column("estoque", width=120)

        self.tree.place(relx=0.01, rely=0.01,
                        relwidth=0.96, relheight=0.97)

        scroll = Scrollbar(frame2, orient="vertical")
        scroll.place(relx=0.97, rely=0.01,
                     relwidth=0.02, relheight=0.97)

        self.tree.configure(yscrollcommand=scroll.set)
        scroll.configure(command=self.tree.yview)

        self.tree.bind("<Double-1>", self.selecionar_produto)

    def salvar_produto(self):

        try:
            nome = self.nome_entry.get()
            categoria = self.categoria_entry.get()
            preco = float(self.preco_entry.get())
            estoque = int(self.estoque_entry.get())

            self.cursor.execute("""
            INSERT INTO produtos(nome,categoria,preco,estoque)
            VALUES(?,?,?,?)
            """, (nome, categoria, preco, estoque))

            self.conn.commit()

            self.listar_produtos()
            self.limpar_campos()

            messagebox.showinfo(
                "Sucesso",
                "Produto cadastrado!"
            )

        except:
            messagebox.showerror(
                "Erro",
                "Verifique os dados."
            )

    def listar_produtos(self):

        self.tree.delete(*self.tree.get_children())

        self.cursor.execute("""
        SELECT * FROM produtos
        ORDER BY nome
        """)

        for item in self.cursor.fetchall():
            self.tree.insert("", END, values=item)

    def buscar_produto(self):

        nome = self.nome_entry.get()

        self.tree.delete(*self.tree.get_children())

        self.cursor.execute("""
        SELECT * FROM produtos
        WHERE nome LIKE ?
        """, ('%' + nome + '%',))

        for item in self.cursor.fetchall():
            self.tree.insert("", END, values=item)

    def alterar_produto(self):

        try:
            codigo = self.id_entry.get()

            self.cursor.execute("""
            UPDATE produtos
            SET nome=?,
                categoria=?,
                preco=?,
                estoque=?
            WHERE id=?
            """, (
                self.nome_entry.get(),
                self.categoria_entry.get(),
                float(self.preco_entry.get()),
                int(self.estoque_entry.get()),
                codigo
            ))

            self.conn.commit()

            self.listar_produtos()
            self.limpar_campos()

            messagebox.showinfo(
                "Sucesso",
                "Produto alterado!"
            )

        except:
            messagebox.showerror(
                "Erro",
                "Selecione um produto."
            )

    def excluir_produto(self):

        try:
            codigo = self.id_entry.get()

            self.cursor.execute("""
            DELETE FROM produtos
            WHERE id=?
            """, (codigo,))

            self.conn.commit()

            self.listar_produtos()
            self.limpar_campos()

            messagebox.showinfo(
                "Sucesso",
                "Produto removido!"
            )

        except:
            messagebox.showerror(
                "Erro",
                "Selecione um produto."
            )

    def selecionar_produto(self, event):

        self.limpar_campos()

        item = self.tree.selection()[0]
        valores = self.tree.item(item, "values")

        self.id_entry.insert(0, valores[0])
        self.nome_entry.insert(0, valores[1])
        self.categoria_entry.insert(0, valores[2])
        self.preco_entry.insert(0, valores[3])
        self.estoque_entry.insert(0, valores[4])

    def limpar_campos(self):

        self.id_entry.delete(0, END)
        self.nome_entry.delete(0, END)
        self.categoria_entry.delete(0, END)
        self.preco_entry.delete(0, END)
        self.estoque_entry.delete(0, END)


Supermercado()