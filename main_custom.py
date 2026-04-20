# Sistema simples de estoque de mercado

estoque = {}  # Dicionário para armazenar os produtos

def adicionar_produto(nome, quantidade):
    if quantidade < 0:
        print(" Número inválido. Não é permitido número negativo.")
        return

    if nome in estoque:
        print(f" Produto '{nome}' já está no estoque. Use a opção 2 para atualizar a quantidade.")
        return

    estoque[nome] = quantidade
    print(f" Produto '{nome}' adicionado com sucesso.")

def remover_produto(nome):
    if nome in estoque:
        del estoque[nome]
        print(f" Produto '{nome}' removido com sucesso.")
    else:
        print(" Produto não encontrado.")

def atualizar_quantidade(nome, quantidade):
    if quantidade < 0:
        print(" Número inválido. Não é permitido número negativo.")
        return

    if nome in estoque:
        estoque[nome] = quantidade
        print(f" Quantidade do produto '{nome}' atualizada para {quantidade}.")
    else:
        print(" Produto não encontrado.")

def mostrar_estoque():
    if not estoque:
        print(" Estoque vazio.")
    else:
        print("\n Estoque atual:")
        for produto, qtd in estoque.items():
            print(f"- {produto}: {qtd} unidades")

# Menu simples para interação
def menu():
    while True:
        print("\n--- Menu Estoque de Mercado ---")
        print("1. Adicionar produto")
        print("2. Atualizar quantidade")
        print("3. Remover produto")
        print("4. Ver estoque")
        print("5. Sair")
        
        escolha = input("Escolha uma opção: ")
        
        if escolha == '1':
            nome = input("Nome do produto: ").strip()
            try:
                qtd = int(input("Quantidade: "))
                adicionar_produto(nome, qtd)
            except ValueError:
                print(" Quantidade inválida. Digite apenas números.")
        elif escolha == '2':
            nome = input("Nome do produto: ").strip()
            try:
                qtd = int(input("Nova quantidade: "))
                atualizar_quantidade(nome, qtd)
            except ValueError:
                print(" Quantidade inválida. Digite apenas números.")
        elif escolha == '3':
            nome = input("Nome do produto a remover: ").strip()
            remover_produto(nome)
        elif escolha == '4':
            mostrar_estoque()
        elif escolha == '5':
            print(" Saindo... Obrigado por usar o sistema!")
            break
        else:
            print(" Opção inválida. Escolha entre 1 e 5.")

# Executa o menu
# menu()
import customtkinter as ctk
import json
import os  #verifica se o arquivo existe
from tkinter import messagebox

# Sistema simples de estoque de mercado

estoque = {} # A função {} significa Dicionários.


#definido o nome do arquivo json
nome_arquivo_estoque = "estoque.json"

#função parea carregar os dados do json
def carregar_estoque():
    #Carrega os dados do json se exixtir
    if os.path.exists(nome_arquivo_estoque):
        try:
            with open(nome_arquivo_estoque, 'r') as arquivo: #'r' é o mode de leitura
                estoque_carregado = json.load(arquivo)
                return estoque_carregado
        except FileNotFoundError:
            #arquivo ainda não existe, retorna vazio
            return{}
        except json.JSONDecodeError:
            #arquivo existe mas esta corrompido
            messagebox.showerror("Erro", "O arquivo está corrompido.")
    else:
        #Arquivo não existe
        return{}
    
estoque = carregar_estoque()

#Pega a os itens dentro da lista e salva no json
def salvar_estoque(estoque):
    try:
        with open(nome_arquivo_estoque, 'w') as arquivo:  #'w' abre o arquivo em mode de escrita
            json.dump(estoque, arquivo, indent=4)
    except IOError:
        messagebox.showerror("Erro", "Erro o estoque no arquivo.")

#adicionar um produto
def adicionar_produto_interface():
    # Limpa o frame atual antes de adicionar novos widgets
    for widget in frame_pagina_2.winfo_children():
        widget.destroy()

    ctk.CTkLabel(frame_pagina_2, text="Adicionar Produto", font=("Arial", 18)).pack(pady=10)

    entrada_nome = ctk.CTkEntry(frame_pagina_2, placeholder_text="Nome do produto", font=("Arial", 14), width=200, height=35)
    entrada_nome.pack(pady=5)

    entrada_qtd = ctk.CTkEntry(frame_pagina_2, placeholder_text="Quantidade", font=("Arial", 14), width=200, height=35)
    entrada_qtd.pack(pady=5)

    entrada_cod = ctk.CTkEntry(frame_pagina_2, placeholder_text="Código do produto", font=("Arial", 14), width=200, height=35)
    entrada_cod.pack(pady=5)

    def confirmar():
        nome = entrada_nome.get()
        nomeformat = nome.capitalize()
        cod = entrada_cod.get()
        try:
            qtd = int(entrada_qtd.get())
            adicionar_produto(nomeformat, int(qtd), cod)
            salvar_estoque(estoque)
            adicionar_produto_interface()
        except ValueError:
            messagebox.showerror("Erro", "Quantidade deve ser um número inteiro.")

    ctk.CTkButton(frame_pagina_2, text="Confirmar", font=("Arial", 14) ,hover_color="green", width=200, height=35, command=confirmar).pack(pady=10)
    ctk.CTkButton(frame_pagina_2, text="Voltar", font=("Arial", 14) ,hover_color="red", width=200, height=35, command=pagina_2).pack(pady=5)


# Função lógica
def adicionar_produto(nome, qtd, cod):
    if not isinstance(qtd, int) or qtd <= 0:
        messagebox.showerror("Erro", "A quantidade deve ser um número inteiro positivo.")
        return

    if cod in estoque:
        messagebox.showwarning("Alerta", f"O código {cod} já está cadastrado para o produto '{estoque[cod]['nome']}'.")
        return
    if qtd < 0:
        messagebox.showerror("Erro","Número inválido. Não é permitido números negativos.")
        return # Sai da função se a quantidade for inválida
    if nome in estoque:
        messagebox.showwarning("Alerta",f"Produto '{nome}' já está no estoque.")
        return

    else:
        estoque[cod] = {"nome": nome, "quantidade": qtd}
        messagebox.showinfo("Sucesso", f"Produto '{nome}' adicionado com {qtd} unidades (Código: {cod}).")

#Remover um produto
def remover_produto_interface():
    # Limpa o frame atual antes de adicionar novos widgets
    for widget in frame_pagina_2.winfo_children():
        widget.destroy()

    ctk.CTkLabel(frame_pagina_2, text="Remover Produto", font=("Arial", 18)).pack(pady=10)

    prod_nome = ctk.CTkEntry(frame_pagina_2, placeholder_text="Nome do produto a ser removido", font=("Arial", 14), width=200, height=35)
    prod_nome.pack(pady=5)


    def confirmar():
        nome = prod_nome.get()
        if nome in estoque:
            remover_produto(nome)
            salvar_estoque(estoque)
            messagebox.showinfo("Sucesso", f"Produto {nome} removido.")
            pagina_2()
        else:
            messagebox.showerror("Erro", f"Produto {nome} não encontrado.")

    ctk.CTkButton(frame_pagina_2, text="Confirmar", font=("Arial", 14) ,hover_color="green", width=200, height=35, command=confirmar).pack(pady=10)
    ctk.CTkButton(frame_pagina_2, text="Voltar", font=("Arial", 14) ,hover_color="red", width=200, height=35, command=pagina_2).pack(pady=5)
    
# Função lógica
def remover_produto(nome):
    if nome in estoque:
        del estoque[nome]
        print(f"Produto '{nome}' removido com sucesso.")
    else:
        print("Produto não encontrado.")


#Atualizar a quantidade
def atualizar_quantidade_interface():
     # Limpa o frame atual antes de adicionar novos widgets
    for widget in frame_pagina_2.winfo_children():
        widget.destroy()

    ctk.CTkLabel(frame_pagina_2, text="Atualizar quantidades", font=("Arial", 18)).pack(pady=10)

    nome_prod = ctk.CTkEntry(frame_pagina_2, placeholder_text="Nome do produto", font=("Arial", 14) , width=200, height=35)
    nome_prod.pack(pady=5)

    qtd_att = ctk.CTkEntry(frame_pagina_2, placeholder_text="Quantidade atualizada", font=("Arial", 14) , width=200, height=35)
    qtd_att.pack(pady=5)

    def confirmar():
        nome = nome_prod.get()
        try:
            qtd = int(qtd_att.get())
            atualizar_quantidade(nome, int(qtd))
            salvar_estoque(estoque)
            subMenu_Att()  # Volta para o menu
        except ValueError:
            messagebox.showerror("Erro", "Quantidade deve ser um número inteiro.")

    ctk.CTkButton(frame_pagina_2, text="Confirmar", font=("Arial", 14) ,hover_color="green", width=200, height=35, command=confirmar).pack(pady=10)
    ctk.CTkButton(frame_pagina_2, text="Voltar", font=("Arial", 14) ,hover_color="red", width=200, height=35, command=subMenu_Att).pack(pady=5)

# Função lógica
def atualizar_quantidade(nome, qtd):
    if qtd < 0:
        messagebox.showerror("Erro","Número inválido. Não é permitido números negativos.")
        return
    if nome in estoque:
        estoque[nome] = qtd
        messagebox.showinfo("Sucesso", f"Quantidade de '{nome}' atualizada, agora possui {qtd} unidades no total.")
    elif nome not in estoque:
        messagebox.showerror("Erro","Produto não encontrado.")

#Atualizar a quantidade
def aumentar_quantidade_interface():
     # Limpa o frame atual antes de adicionar novos widgets
    for widget in frame_pagina_2.winfo_children():
        widget.destroy()

    ctk.CTkLabel(frame_pagina_2, text="Aumentar quantidade", font=("Arial", 18)).pack(pady=10)

    nome_prod = ctk.CTkEntry(frame_pagina_2, placeholder_text="Nome do produto", font=("Arial", 14), width=200, height=35)
    nome_prod.pack(pady=5)

    qtd_att = ctk.CTkEntry(frame_pagina_2, placeholder_text="Quantidade a mais", font=("Arial", 14), width=200, height=35)
    qtd_att.pack(pady=5)

    def confirmar():
        nome = nome_prod.get()
        try:
            qtd = int(qtd_att.get())
            atualizar_quantidade_soma(nome, int(qtd))
            salvar_estoque(estoque)
            subMenu_Att()  # Volta para o menu
        except ValueError:
            messagebox.showerror("Erro", "Quantidade deve ser um número inteiro.")

    ctk.CTkButton(frame_pagina_2, text="Confirmar", font=("Arial", 14) ,hover_color="green", width=200, height=35, command=confirmar).pack(pady=10)
    ctk.CTkButton(frame_pagina_2, text="Voltar", font=("Arial", 14) ,hover_color="red", width=200, height=35, command=subMenu_Att).pack(pady=5)

def atualizar_quantidade_soma(nome, qtd):
    if nome in estoque:
        estoque[nome] += qtd
        messagebox.showinfo("Sucesso", f"Quantidade de '{nome}' atualizada, agora possui {qtd} unidades a mais.")
    else:
        messagebox.showerror("Erro","Produto não encontrado.")

#Atualizar a quantidade
def subtrair_quantidade_interface():
     # Limpa o frame atual antes de adicionar novos widgets
    for widget in frame_pagina_2.winfo_children():
        widget.destroy()

    ctk.CTkLabel(frame_pagina_2, text="Subtrair quantidade", font=("Arial", 18)).pack(pady=10)

    nome_prod = ctk.CTkEntry(frame_pagina_2, placeholder_text="Nome do produto", font=("Arial", 14), width=200, height=35)
    nome_prod.pack(pady=5)

    qtd_att = ctk.CTkEntry(frame_pagina_2, placeholder_text="Quantidade a menos", font=("Arial", 14) , width=200, height=35)
    qtd_att.pack(pady=5)

    def confirmar():
        nome = nome_prod.get()
        try:
            qtd = int(qtd_att.get())
            atualizar_quantidade_sub(nome, int(qtd))
            salvar_estoque(estoque)
            subMenu_Att()  # Volta para o menu
        except ValueError:
            messagebox.showerror("Erro", "Quantidade deve ser um número inteiro.")

    ctk.CTkButton(frame_pagina_2, text="Confirmar", font=("Arial", 14) ,hover_color="green", width=200, height=35, command=confirmar).pack(pady=10)
    ctk.CTkButton(frame_pagina_2, text="Voltar", font=("Arial", 14) ,hover_color="red", width=200, height=35, command=subMenu_Att).pack(pady=5)

def atualizar_quantidade_sub(nome, qtd):
    if nome in estoque:
        estoque[nome] -= qtd
        messagebox.showinfo("Sucesso", f"Quantidade de '{nome}' atualizada, agora possui {qtd} unidades a menos.")
    else:
        messagebox.showerror("Erro","Produto não encontrado.")

#mostrar o estoque
def mostrar_estoque_interface():
    # Limpa o frame atual
    for widget in frame_pagina_2.winfo_children():
        widget.destroy()

    ctk.CTkLabel(frame_pagina_2, text="Estoque Atual", font=("Arial", 20)).pack(pady=10)

    # Frame rolável
    scroll_frame = ctk.CTkScrollableFrame(frame_pagina_2, width=400, height=300)
    scroll_frame.pack(pady=10)

    if not estoque:
        ctk.CTkLabel(scroll_frame, text="Estoque vazio.", font=("Arial", 14)).pack(pady=10)
    else:
        for cod, dados in estoque.items():
            nome = dados['nome']
            qtd = dados['quantidade']
            texto = f"- {nome} - {qtd} unidades (código: {cod})"
            ctk.CTkLabel(scroll_frame, text=texto, font=("Arial", 14)).pack(anchor="w", padx=10, pady=2)

    # Botão para voltar ao menu
    ctk.CTkButton(frame_pagina_2, text="Voltar", font=("Arial", 14) , hover_color="red", width=200, height=35, command=pagina_2).pack(pady=10)

# Função lógica
def mostrar_estoque():
    if not estoque:
        print("Estoque vazio.")
    else:
        print("\nEstoque atual:")
        for produto, qtd in estoque.items():
            print(f"- {produto}: {qtd} unidades")

# Criação da janela principal
janela = ctk.CTk()
# Definição do título da janela
janela.title("Estoque")
# Tamanho da janela
janela.geometry("1400x900")

#Tema padrão da janela 
ctk.set_appearance_mode("light")
#Função para o tema ser escolhido pelo usuário
def AlteraTema():
    if switch.get():  # Verifica se o switch está ativado
        ctk.set_appearance_mode("dark")
    else:
        ctk.set_appearance_mode("light")

# Criando os frames para as páginas
frame_pagina_1 = ctk.CTkFrame(janela)
frame_pagina_2 = ctk.CTkFrame(janela)

# Colocando os frames numa lista para facilitar o gerenciamento
all_frames = [frame_pagina_1, frame_pagina_2]

# Função para trocar entre frames
def mostrar_frame(frame):
    # Levanta o frame para o topo da pilha e esconde os outros
    for f in all_frames:
        f.pack_forget()
    frame.pack(fill="both", expand=True)

# Criando o menu
menu_frame = ctk.CTkFrame(janela)
menu_frame.pack(side="top", fill="x", pady= 6)

# Criando o switch
switch = ctk.CTkSwitch(menu_frame, text='', command=AlteraTema)
switch.pack(pady=10, side="right")
label_menu = ctk.CTkLabel(menu_frame, text="Alterar tema  ").pack(side="right")

# Função para a página 1
def pagina_1():
    for widget in frame_pagina_1.winfo_children():
        widget.destroy()
        
    mostrar_frame(frame_pagina_1)
    label_pagina_1 = ctk.CTkLabel(frame_pagina_1, text="Bem vindo(a) ao estoque!", font=("Arial", 20))
    label_pagina_1.pack(pady=20)
    button = ctk.CTkButton(frame_pagina_1, text="Entrar", font=("Arial", 14) ,hover_color="green", width=200, height=35, command=pagina_2) 
    button.pack(pady=20)


def subMenu_Att():
    for widget in frame_pagina_2.winfo_children():
        widget.destroy()

    ctk.CTkButton(frame_pagina_2, text="Adicionar quantidade", font=("Arial", 14) ,hover_color="green", width=200, height=35, command=aumentar_quantidade_interface).pack(pady=20)
    ctk.CTkButton(frame_pagina_2, text="Subtrair quantidade", font=("Arial", 14) ,hover_color="green", width=200, height=35, command=subtrair_quantidade_interface).pack(pady=20)
    ctk.CTkButton(frame_pagina_2, text="Alterar quantidade", font=("Arial", 14) ,hover_color="green", width=200, height=35, command=atualizar_quantidade_interface).pack(pady=20)
    ctk.CTkButton(frame_pagina_2, text="Voltar", font=("Arial", 14) ,hover_color="red", width=200, height=35, command=pagina_2).pack(pady=10)

def pagina_2():
    for widget in frame_pagina_2.winfo_children():
        widget.destroy()

    mostrar_frame(frame_pagina_2)
    # Menu simples para interação
    ctk.CTkLabel(frame_pagina_2, text="\n Menu Estoque de Mercado", font=("Arial", 20)).pack(pady=20)
    ctk.CTkButton(frame_pagina_2, text="Adicionar produto", font=("Arial", 14) ,hover_color="green", width=200, height=35, command=adicionar_produto_interface).pack(pady=20)
    ctk.CTkButton(frame_pagina_2, text="Atualizar quantidade", font=("Arial", 14) ,hover_color="green", width=200, height=35, command=subMenu_Att).pack(pady=20)
    ctk.CTkButton(frame_pagina_2, text="Remover produto", font=("Arial", 14) ,hover_color="green", width=200, height=35, command=remover_produto_interface).pack(pady=20)
    ctk.CTkButton(frame_pagina_2, text="Ver estoque", font=("Arial", 14) ,hover_color="green", width=200, height=35, command=mostrar_estoque_interface).pack(pady=20)
    ctk.CTkButton(frame_pagina_2, text="Sair", font=("Arial", 14) ,hover_color="red", width=200, height=35, command=pagina_1).pack(pady=20)
    
  


# Adiciona conteúdo nas páginas
pagina_1()  # Chama a função que define o conteúdo da página 1, é chamada inicialmente, quando se abre a janela


def ao_fechar():
    salvar_estoque(estoque)
    janela.destroy()

janela.protocol("WM_DELETE_WINDOW", ao_fechar)
# Iniciando a interface gráfica
janela.mainloop()

'''
matriz_estoque = [["Produto", "Quantidade"]] + [[p, q] for p, q in estoque.items()] # transforma o dict em matriz

.capitalize() deixa a primeira letra maiuscula e as restantes minuscula
testes:

#criação de frames (tipo uma div)
frame = ctk.CTkFrame(master=janela)
frame.pack(padx=20, pady=20)

label_in_frame = ctk.CTkLabel(master=frame, text="Dentro de um frame!")
label_in_frame.pack(padx=10, pady=10)
'''
