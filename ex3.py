# Índice de Massa Corporal (IMC) 

import os
os.system('cls' if os.name == 'nt' else 'clear')

d={"altura":{},
   "peso":{},
   "IMC":{}}


def registraAltura(d: dict):
    while True:
        try:
            nome = input("Digite o nome da pessoa (ou 'sair' para encerrar): ")
            if nome.lower() == 'sair' or nome == '':
                break
            altura = float(input(f"Digite a altura de {nome} em metros: "))
            d["altura"][nome] = altura
        except ValueError:
            print("Entrada inválida. Tente novamente.")
            
def registraPeso(d: dict):
    while True:
        try:
            nome = input("Digite o nome da pessoa (ou 'sair' para encerrar): ")
            if nome.lower() == 'sair' or nome == '':
                break
            peso = float(input(f"Digite o peso de {nome} em kg: "))
            d["peso"][nome] = peso
        except ValueError:
            print("Entrada inválida. Tente novamente.")

def calculaIMC(d: dict):
    os.system('cls' if os.name == 'nt' else 'clear')
    for nome in d["altura"]:
        if nome in d["peso"]:
            altura = d["altura"][nome]
            peso = d["peso"][nome]
            imc = peso / (altura ** 2)
            d["IMC"][nome] = imc
            print(f"{nome} - Altura: {altura} m, Peso: {peso} kg, IMC: {imc:.2f}")
        else:
            print(f"Peso não registrado para {nome}. Não foi possível calcular o IMC.")
def Menu(d: dict):
    while True:
        try:
            print("1 - Registrar altura\n 2 - Registrar peso\n 3 - Calcular IMC\n 4 - Sair")
            escolha=int(input("Escolha:  "))
            match escolha:
                case 1:
                    registraAltura(d)
                case 2:
                    registraPeso(d)
                case 3: 
                    calculaIMC(d)
                case 4:
                    os.system('cls' if os.name == 'nt' else 'clear')
                    print("Encerrando o programa.")
                    break
        except ValueError:
            print("Entrada inválida. Tente novamente.")
            continue

Menu(d)