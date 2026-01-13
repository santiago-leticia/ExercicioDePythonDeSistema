#Sistema de cadastrar uma contar

import os
os.system('cls' if os.name == 'nt' else 'clear')


d={}

def menu(d: dict):
    while True:
        print("=== Menu ===")
        print("1. Cadastrar Conta")
        print("2. Entrar Contas")
        print("3. Sair")
        escolha = int(input("Escolha uma opção: "))  

        match escolha:
            case 1:
                cadastrar_conta(d)
            case 2:
                entrar_conta(d)

def cadastrar_conta(d: dict):
    os.system('cls' if os.name == 'nt' else 'clear')
    nome = input("Digite seu nome: ")
    senha = input("Digite sua senha: ")
    print(f"Conta cadastrada com sucesso para {nome}!") 
    d[nome] = senha

def entrar_conta(d: dict):
    os.system('cls' if os.name == 'nt' else 'clear')
    nome = input("Digite seu nome: ")
    senha = input("Digite sua senha: ")
    if nome in d and d[nome] == senha:
        print(f"Bem-vindo de volta, {nome}!")
    else:
        print("Nome ou senha incorretos.")

menu(d)
