import os 
os.system('cls' if os.name == 'nt' else 'clear')
d={}

def quantidadeDeVendas(d: dict):
    while True:
        try:
            vendas = input("Digite o o nome do produto vendido:   ")
            if vendas.lower() == 'sair' or vendas == '':
                os.system('cls' if os.name == 'nt' else 'clear')
                print("\nResumo das vendas realizadas:")
                for produto, quantidade in d.items():
                    print(f"Produto: {produto} | Quantidade vendida: {quantidade}")
                qualValorMaisVendeu(d)
                break
            else:
                quantidade = int(input("Digite a quantidade vendida: "))
                adicionarNoDicionario(d, vendas, quantidade)
        except ValueError:
            print("Entrada inválida. Tente novamente.")
            continue

def adicionarNoDicionario(d: dict, vendas: str, quantidade: int)->None:
        if vendas in d:
            d[vendas] += quantidade
        else:
            d[vendas] = quantidade

def qualValorMaisVendeu(d: dict):
    print("\nAnalisando qual produto mais vendeu:")
    maiorValor= max(d.values())
    for produto, quantidade in d.items():
        if quantidade == maiorValor:
            print(f"\nO produto que mais vendeu foi: {produto} com {quantidade} unidades vendidas.")

quantidadeDeVendas(d)
            