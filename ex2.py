import os
os.system('cls' if os.name == 'nt' else 'clear')

#Valiar questao de gastos

d=[]
def registrarGastos(d: list):
    try:
        Limite = float(input("Digite o limite de gastos para o mês: "))
        while True:
            gasto = input("Digite o valor do gasto realizado (ou 'sair' para encerrar): ")
            if gasto.lower() == 'sair' or gasto == '':
                calcularTotalGastos(d, Limite)
                break
            else:
                valor = float(gasto)
                d.append(valor)
       
    except TypeError:
        print("Entrada inválida. Tente novamente.")
        

def calcularTotalGastos(d: list, Limite: float)-> None:
    os.system('cls' if os.name == 'nt' else 'clear')
    total = sum(d)
    if total > Limite:
        print(f"Você excedeu o limite de gastos! Total gasto: R$ {total:.2f}, Limite: R$ {Limite:.2f}") 
    else:
        print(f"Você está dentro do limite de gastos. Total gasto: R$ {total:.2f}, Limite: R$ {Limite:.2f}")

registrarGastos(d)