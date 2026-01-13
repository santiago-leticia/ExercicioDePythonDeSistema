import os
os.system('cls' if os.name == 'nt' else 'clear')

clientes = ["João", "Maria", "Carlos", "Ana", "Beatriz"]

'''while clientes:
    cliente_atendido = clientes.pop(0)
    print(f"Atendendo o cliente: {cliente_atendido}")'''

for cliente in clientes:
    print(f"Atendendo o cliente: {cliente}")

