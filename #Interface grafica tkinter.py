#importar biblioteca tkinter
import tkinter as tk
from tkinter import messagebox
import sqlite3

#criar janela principal
janela = tk.Tk()
janela.title("Cadastro de Cliente")
janela.geometry("300x200")
#criar textos
tk.Label(janela, text="Nome:").pack()
entrada_nome = tk.Entry(janela)
entrada_nome.pack()

tk.Label(janela, text="E-mail:").pack()
entrada_email = tk.Entry(janela)
entrada_email.pack()

#criar cadastros
def cadastrar():
    nome = entrada_nome.get()
    email = entrada_email.get()

    if nome == "" or email == "":
        messagebox.showwarning("Erro", "Preencha todos os campos!")
    else:
        # Banco de dados
        conexao = sqlite3.connect("clientes.db")
        cursor = conexao.cursor()
        cursor.execute(
            "INSERT INTO clientes (nome, email) VALUES (?, ?)",
            (nome, email)
        )
        conexao.commit()
        messagebox.showinfo("Sucesso", "Cliente cadastrado com sucesso!")

tk.Button(janela, text="Cadastrar", command=cadastrar).pack(pady=10)

#manter janela aberta
janela.mainloop()

