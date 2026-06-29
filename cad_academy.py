from tkinter import *
from tkinter import ttk, messagebox
import sqlite3


class Aplicativo:
    def __init__(self):
        self.root = Tk()
        self.tela()
        self.criar_banco()
        self.frames_tela()
        self.widgets_frame1()
        self.lista_frame2()
        self.select_lista()
        self.root.mainloop()

    def tela(self):
        self.root.title("Cadastro da Academia")
        self.root.configure(background='lightgrey')
        self.root.geometry("800x600")
        self.root.resizable(True, True)

    def frames_tela(self):
        self.frame_1 = Frame(self.root, bd=4, bg='grey')
        self.frame_1.place(relx=0.02, rely=0.02,
                           relwidth=0.96, relheight=0.40)

        self.frame_2 = Frame(self.root, bd=4, bg='grey')
        self.frame_2.place(relx=0.02, rely=0.45,
                           relwidth=0.96, relheight=0.52)

    def widgets_frame1(self):

        self.lb_id = Label(self.frame_1, text="ID")
        self.lb_id.place(relx=0.02, rely=0.05)

        self.entry_id = Entry(self.frame_1)
        self.entry_id.place(relx=0.02, rely=0.15,
                            relwidth=0.10, relheight=0.10)

        self.lb_nome = Label(self.frame_1, text="Nome")
        self.lb_nome.place(relx=0.15, rely=0.05)

        self.entry_nome = Entry(self.frame_1)
        self.entry_nome.place(relx=0.15, rely=0.15,
                              relwidth=0.35, relheight=0.10)

        self.lb_senha = Label(self.frame_1, text="Senha")
        self.lb_senha.place(relx=0.55, rely=0.05)

        self.entry_senha = Entry(self.frame_1, show="*")
        self.entry_senha.place(relx=0.55, rely=0.15,
                               relwidth=0.25, relheight=0.10)

        self.bt_limpar = Button(
            self.frame_1,
            text="Limpar",
            command=self.limpar_campos
        )
        self.bt_limpar.place(relx=0.05, rely=0.60,
                             relwidth=0.12, relheight=0.15)

        self.bt_buscar = Button(
            self.frame_1,
            text="Buscar",
            command=self.buscar_cliente
        )
        self.bt_buscar.place(relx=0.20, rely=0.60,
                             relwidth=0.12, relheight=0.15)

        self.bt_novo = Button(
            self.frame_1,
            text="Salvar",
            command=self.add_cliente
        )
        self.bt_novo.place(relx=0.35, rely=0.60,
                           relwidth=0.12, relheight=0.15)

        self.bt_apagar = Button(
            self.frame_1,
            text="Apagar",
            command=self.deleta_cliente
        )
        self.bt_apagar.place(relx=0.50, rely=0.60,
                             relwidth=0.12, relheight=0.15)

    def lista_frame2(self):

        self.listaCli = ttk.Treeview(
            self.frame_2,
            height=3,
            columns=("col1", "col2", "col3")
        )

        self.listaCli.heading("#0", text="")
        self.listaCli.heading("#1", text="ID")
        self.listaCli.heading("#2", text="Nome")
        self.listaCli.heading("#3", text="Senha")

        self.listaCli.column("#0", width=1)
        self.listaCli.column("#1", width=50)
        self.listaCli.column("#2", width=250)
        self.listaCli.column("#3", width=150)

        self.listaCli.place(relx=0.01, rely=0.01,
                            relwidth=0.95, relheight=0.95)

        self.scroolLista = Scrollbar(
            self.frame_2,
            orient='vertical'
        )

        self.listaCli.configure(
            yscroll=self.scroolLista.set
        )

        self.scroolLista.place(
            relx=0.96,
            rely=0.01,
            relwidth=0.03,
            relheight=0.95
        )

        self.listaCli.bind(
            "<Double-1>",
            self.OnDoubleClick
        )

    # ==========================
    # BANCO DE DADOS
    # ==========================

    def criar_banco(self):
        self.conn = sqlite3.connect("academia.db")
        self.cursor = self.conn.cursor()

        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS alunos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                senha TEXT NOT NULL
            );
        """)

        self.conn.commit()

    def desconecta_bd(self):
        self.conn.close()

    # ==========================
    # FUNÇÕES
    # ==========================

    def limpar_campos(self):
        self.entry_id.delete(0, END)
        self.entry_nome.delete(0, END)
        self.entry_senha.delete(0, END)

    def add_cliente(self):

        nome = self.entry_nome.get()
        senha = self.entry_senha.get()

        if nome == "" or senha == "":
            messagebox.showwarning(
                "Aviso",
                "Preencha Nome e Senha."
            )
            return

        self.conn = sqlite3.connect("academia.db")
        self.cursor = self.conn.cursor()

        self.cursor.execute("""
            INSERT INTO alunos(nome, senha)
            VALUES (?, ?)
        """, (nome, senha))

        self.conn.commit()
        self.desconecta_bd()

        self.select_lista()
        self.limpar_campos()

        messagebox.showinfo(
            "Sucesso",
            "Cadastro salvo!"
        )

    def select_lista(self):

        self.listaCli.delete(*self.listaCli.get_children())

        self.conn = sqlite3.connect("academia.db")
        self.cursor = self.conn.cursor()

        lista = self.cursor.execute("""
            SELECT id, nome, senha
            FROM alunos
            ORDER BY nome ASC
        """)

        for i in lista:
            self.listaCli.insert(
                "",
                END,
                values=i
            )

        self.desconecta_bd()

    def buscar_cliente(self):

        nome = self.entry_nome.get()

        self.listaCli.delete(*self.listaCli.get_children())

        self.conn = sqlite3.connect("academia.db")
        self.cursor = self.conn.cursor()

        self.cursor.execute("""
            SELECT id, nome, senha
            FROM alunos
            WHERE nome LIKE ?
        """, ('%' + nome + '%',))

        resultados = self.cursor.fetchall()

        for item in resultados:
            self.listaCli.insert(
                "",
                END,
                values=item
            )

        self.desconecta_bd()

    def deleta_cliente(self):

        codigo = self.entry_id.get()

        if codigo == "":
            messagebox.showwarning(
                "Aviso",
                "Selecione um cadastro."
            )
            return

        self.conn = sqlite3.connect("academia.db")
        self.cursor = self.conn.cursor()

        self.cursor.execute("""
            DELETE FROM alunos
            WHERE id = ?
        """, (codigo,))

        self.conn.commit()
        self.desconecta_bd()

        self.limpar_campos()
        self.select_lista()

        messagebox.showinfo(
            "Sucesso",
            "Cadastro removido!"
        )

    def OnDoubleClick(self, event):

        self.limpar_campos()

        for item in self.listaCli.selection():
            col1, col2, col3 = self.listaCli.item(
                item,
                'values'
            )

            self.entry_id.insert(END, col1)
            self.entry_nome.insert(END, col2)
            self.entry_senha.insert(END, col3)


Aplicativo()