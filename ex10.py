import os 
os.system('cls' if os.name == 'nt' else 'clear')
'''
def idade(ano_atual: int, ano_nascimento: int) -> int:
    return ano_atual - ano_nascimento

ano_atual= int(input("Digite o ano atual: "))
ano_nascimento= int(input("Digite o ano de nascimento: "))  

idade_calculada= idade(ano_atual, ano_nascimento)
print(f"Sua idade é: {idade_calculada} anos")'''
'''
palavra= input("Digite uma palavra: ")

def contarLetras(palavra: str) -> int:
    return len(palavra)

quantidade_letras= contarLetras(palavra)
print(f"A palavra '{palavra}' tem {quantidade_letras} letras.")
'''
#converter string para int
'''
listas=["10", "20", "50", "40"]
def converter_para_inteiro(valor):
    try:
        return [int(valor) for valor in listas]
    except ValueError:
        print("Erro: O valor fornecido não é um número inteiro válido.")
        return 0
    
def verificar(listas:list):
    for valor in listas:
        if not isinstance(valor, int):
            return "Erro convecao"
    return "Todos os valores são inteiros."

lista_convertida= converter_para_inteiro(listas)
resultado_verificacao= verificar(lista_convertida)
print(f"Lista convertida: {lista_convertida}")
print(f"Resultado da verificação: {resultado_verificacao}")
'''

'''
produtos = input("Digite os produtos separados por vírgula: ").split(",") 
precos = input("Digite os preços separados por vírgula: ").split(",") 
 
for produto, preco in zip(produtos, precos): 
    print(f"{produto.strip()}: {preco.strip()}") 
'''

def calcular():
    u= float(input("Digite o valor: "))
    s=float(input("Digite o segundo valor: "))
    operacao= input("Digite a operação (+, -, *, /): ")
    calculadoraFormula(u, s, operacao)

def calculadoraFormula(u: float, s: float, operacao: str) -> float:
    soma = lambda x, y: x + y 

    subtrai = lambda x, y: x - y 

    multiplica = lambda x, y: x * y 

    divide = lambda x, y: x / y if y != 0 else "Erro: Divisão por zero" 
    r=calcularResultado(u, s, operacao, soma, subtrai, multiplica, divide)
    print(f"O resultado de {u} {operacao} {s} é: {r}")

def calcularResultado(u: float, s: float, operacao: str, soma, subtrai, multiplica, divide) -> float:
    match operacao:
        case '+':
            return soma(u, s)
        case '-':
            return subtrai(u, s)
        case '*':
            return multiplica(u, s)
        case '/':
            return divide(u, s)
        case _:
            return "Erro: Operação inválida"
        
calcular()
        
