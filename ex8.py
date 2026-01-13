import os

#Sistema de bliblioteca

os.system('cls' if os.name == 'nt' else 'clear')

ResgritoDeGenro= {
    "Ficção": {"Duna":{"estoque": 5}, "Neuromancer":{"estoque": 3}, "Fundação":{"estoque": 7}},
    "Romance": {"Orgulho e Preconceito":{"estoque": 4}, "O Amor nos Tempos do Cólera":{"estoque": 6}},
    "Mistério": {"O Código Da Vinci":{"estoque": 2}, "A Sombra do Vento":{"estoque": 8}},
    "Fantasia": {"O Senhor dos Anéis":{"estoque": 10}, "Harry Potter e a Pedra Filosofal":{"estoque": 9}},
    "Ciência Ficção": {"1984":{"estoque": 5}, "Fahrenheit 451":{"estoque": 7}},
    "Terror": {"O Iluminado":{"estoque": 3}, "It":{"estoque": 6}},
    "Histórico": {"A Revolução Francesa":{"estoque": 1}, "A Guerra dos Cem Anos":{"estoque": 1}},
    "Biografia": {"Steve Jobs":{"estoque": 2}, "Napoleão Bonaparte":{"estoque": 3}},
    "Autoajuda": {"Como Fazer Amigos e Influenciar Pessoas":{"estoque": 4}, "O Poder do Hábito":{"estoque": 5}},
    "Infantil": {"Alice no País das Maravilhas":{"estoque": 6}, "O Pequeno Príncipe":{"estoque": 7}}
}

def Menu(resgritoDeGenro: dict):
    while True:
        os.system('cls' if os.name == 'nt' else 'clear')
        print("Bem vindo a Biblioteca!")
        print("1 - Ver gêneros disponíveis\n 2 - Ver livros por gênero\n 3 - procurar livros\n5 - Sair")

        escolha= int(input("Escolha: "))
        match escolha:
            case 1:
                verGeneros(resgritoDeGenro)
            case 2:
                verLivrosPorGenero(resgritoDeGenro)
            case 3:
                procurarLivros(resgritoDeGenro)
            case 5:
                VerOEstoqueDoLivro(resgritoDeGenro)
            case 4:
                os.system('cls' if os.name == 'nt' else 'clear')    
                print("Encerrando o programa.")
                break

def verGeneros(resgritoDeGenro: dict):
    os.system('cls' if os.name == 'nt' else 'clear')
    print("Gêneros disponíveis:")
    for genero in resgritoDeGenro.keys():
        print(f"- {genero}")
    input("Pressione Enter para continuar...")


def verLivrosPorGenero(resgritoDeGenro: dict):
    os.system('cls' if os.name == 'nt' else 'clear')
    genero= input("Digite o gênero que deseja ver os livros: ")
    if genero in resgritoDeGenro:
        print(f"Livros no gênero {genero}:")
        for livro in resgritoDeGenro[genero]:
            print(f"- {livro}")
    else:
        print("Gênero não encontrado.")

def procurarLivros(resgritoDeGenro: dict):
    os.system('cls' if os.name == 'nt' else 'clear')
    termo= input("Digite o termo que deseja procurar nos livros: ").lower()
    for genero, livros in resgritoDeGenro.items():
        encontrados = [livro for livro in livros if termo in livro.lower()]
        if encontrados:
            print(f"Livros encontrados no gênero {genero}:")
            for livro in encontrados:
                print(f"- {livro}")
    
    input("Pressione Enter para continuar...")            

def VerOEstoqueDoLivro(resgritoDeGenro: dict):
    os.system('cls' if os.name == 'nt' else 'clear')
    genero= input("Digite o gênero do livro: ")
    livro= input("Digite o nome do livro: ")
    if genero in resgritoDeGenro:
        if livro in resgritoDeGenro[genero]:
            estoque = resgritoDeGenro[genero][livro]["estoque"]
            print(f"O estoque do livro '{livro}' no gênero '{genero}' é: {estoque}")
        else:
            print(f"O livro '{livro}' não foi encontrado no gênero '{genero}'.")
    else:
        print(f"O gênero '{genero}' não foi encontrado na biblioteca.")
Menu(ResgritoDeGenro)