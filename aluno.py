from tkinter import *
from tkinter import ttk, messagebox
import sqlite3


class CadastroAlunos:

    def __init__(self):
        self.root = Tk()
        self.root.title("Cadastro de Alunos")
        self.root.geometry("1100x650")
        self.root.configure(bg="#e6e6e6")

        self.criar_banco()
        self.criar_tela()
        self.listar_alunos()

        self.root.mainloop()

    def criar_banco(self):
        self.conn = sqlite3.connect("alunos.db")
        self.cursor = self.conn.cursor()

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS alunos(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            idade INTEGER,
            telefone TEXT,
            email TEXT,
            curso TEXT
        )
        """)

        self.conn.commit()

    def criar_tela(self):

        frame1 = Frame(self.root, bg="lightgray", bd=3)
        frame1.place(relx=0.01, rely=0.01, relwidth=0.98, relheight=0.32)

        frame2 = Frame(self.root, bg="lightgray", bd=3)
        frame2.place(relx=0.01, rely=0.35, relwidth=0.98, relheight=0.64)

        Label(frame1, text="ID").place(relx=0.02, rely=0.05)
        self.id_entry = Entry(frame1)
        self.id_entry.place(relx=0.02, rely=0.18, relwidth=0.08)

        Label(frame1, text="Nome").place(relx=0.12, rely=0.05)
        self.nome_entry = Entry(frame1)
        self.nome_entry.place(relx=0.12, rely=0.18, relwidth=0.25)

        Label(frame1, text="Idade").place(relx=0.40, rely=0.05)
        self.idade_entry = Entry(frame1)
        self.idade_entry.place(relx=0.40, rely=0.18, relwidth=0.10)

        Label(frame1, text="Telefone").place(relx=0.53, rely=0.05)
        self.telefone_entry = Entry(frame1)
        self.telefone_entry.place(relx=0.53, rely=0.18, relwidth=0.18)

        Label(frame1, text="E-mail").place(relx=0.02, rely=0.45)
        self.email_entry = Entry(frame1)
        self.email_entry.place(relx=0.02, rely=0.58, relwidth=0.30)

        Label(frame1, text="Curso").place(relx=0.35, rely=0.45)
        self.curso_entry = Entry(frame1)
        self.curso_entry.place(relx=0.35, rely=0.58, relwidth=0.25)

        Button(
            frame1,
            text="Salvar",
            bg="green",
            fg="white",
            command=self.salvar_aluno
        ).place(relx=0.65, rely=0.15, relwidth=0.12)

        Button(
            frame1,
            text="Buscar",
            bg="blue",
            fg="white",
            command=self.buscar_aluno
        ).place(relx=0.80, rely=0.15, relwidth=0.12)

        Button(
            frame1,
            text="Alterar",
            bg="orange",
            fg="white",
            command=self.alterar_aluno
        ).place(relx=0.65, rely=0.55, relwidth=0.12)

        Button(
            frame1,
            text="Excluir",
            bg="red",
            fg="white",
            command=self.excluir_aluno
        ).place(relx=0.80, rely=0.55, relwidth=0.12)

        Button(
            frame1,
            text="Limpar",
            command=self.limpar_campos
        ).place(relx=0.50, rely=0.55, relwidth=0.12)

        self.tree = ttk.Treeview(
            frame2,
            columns=("id", "nome", "idade",
                     "telefone", "email", "curso"),
            show="headings"
        )

        self.tree.heading("id", text="ID")
        self.tree.heading("nome", text="Nome")
        self.tree.heading("idade", text="Idade")
        self.tree.heading("telefone", text="Telefone")
        self.tree.heading("email", text="E-mail")
        self.tree.heading("curso", text="Curso")

        self.tree.column("id", width=60)
        self.tree.column("nome", width=220)
        self.tree.column("idade", width=80)
        self.tree.column("telefone", width=150)
        self.tree.column("email", width=250)
        self.tree.column("curso", width=180)

        self.tree.place(
            relx=0.01,
            rely=0.01,
            relwidth=0.96,
            relheight=0.97
        )

        scroll = Scrollbar(frame2, orient="vertical")
        scroll.place(
            relx=0.97,
            rely=0.01,
            relwidth=0.02,
            relheight=0.97
        )

        self.tree.configure(
            yscrollcommand=scroll.set
        )

        scroll.configure(
            command=self.tree.yview
        )

        self.tree.bind(
            "<Double-1>",
            self.selecionar_aluno
        )

    def salvar_aluno(self):

        nome = self.nome_entry.get()

        if nome == "":
            messagebox.showwarning(
                "Aviso",
                "Informe o nome do aluno."
            )
            return

        self.cursor.execute("""
        INSERT INTO alunos(
            nome,
            idade,
            telefone,
            email,
            curso
        )
        VALUES (?, ?, ?, ?, ?)
        """, (
            self.nome_entry.get(),
            self.idade_entry.get(),
            self.telefone_entry.get(),
            self.email_entry.get(),
            self.curso_entry.get()
        ))

        self.conn.commit()

        self.listar_alunos()
        self.limpar_campos()

        messagebox.showinfo(
            "Sucesso",
            "Aluno cadastrado com sucesso!"
        )

    def listar_alunos(self):

        self.tree.delete(*self.tree.get_children())

        self.cursor.execute("""
        SELECT * FROM alunos
        ORDER BY nome
        """)

        for aluno in self.cursor.fetchall():
            self.tree.insert("", END, values=aluno)

    def buscar_aluno(self):

        nome = self.nome_entry.get()

        self.tree.delete(*self.tree.get_children())

        self.cursor.execute("""
        SELECT * FROM alunos
        WHERE nome LIKE ?
        """, ('%' + nome + '%',))

        for aluno in self.cursor.fetchall():
            self.tree.insert("", END, values=aluno)

    def alterar_aluno(self):

        codigo = self.id_entry.get()

        if codigo == "":
            messagebox.showwarning(
                "Aviso",
                "Selecione um aluno."
            )
            return

        self.cursor.execute("""
        UPDATE alunos
        SET nome=?,
            idade=?,
            telefone=?,
            email=?,
            curso=?
        WHERE id=?
        """, (
            self.nome_entry.get(),
            self.idade_entry.get(),
            self.telefone_entry.get(),
            self.email_entry.get(),
            self.curso_entry.get(),
            codigo
        ))

        self.conn.commit()

        self.listar_alunos()
        self.limpar_campos()

        messagebox.showinfo(
            "Sucesso",
            "Cadastro atualizado!"
        )

    def excluir_aluno(self):

        codigo = self.id_entry.get()

        if codigo == "":
            messagebox.showwarning(
                "Aviso",
                "Selecione um aluno."
            )
            return

        self.cursor.execute("""
        DELETE FROM alunos
        WHERE id=?
        """, (codigo,))

        self.conn.commit()

        self.listar_alunos()
        self.limpar_campos()

        messagebox.showinfo(
            "Sucesso",
            "Aluno removido!"
        )

    def selecionar_aluno(self, event):

        self.limpar_campos()

        item = self.tree.selection()[0]
        valores = self.tree.item(item, "values")

        self.id_entry.insert(0, valores[0])
        self.nome_entry.insert(0, valores[1])
        self.idade_entry.insert(0, valores[2])
        self.telefone_entry.insert(0, valores[3])
        self.email_entry.insert(0, valores[4])
        self.curso_entry.insert(0, valores[5])

    def limpar_campos(self):

        self.id_entry.delete(0, END)
        self.nome_entry.delete(0, END)
        self.idade_entry.delete(0, END)
        self.telefone_entry.delete(0, END)
        self.email_entry.delete(0, END)
        self.curso_entry.delete(0, END)


CadastroAlunos()