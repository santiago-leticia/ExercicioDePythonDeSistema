import os 
os.system('cls' if os.name == 'nt' else 'clear')

l= [24,63,54,75,34,24]

#Numero maior na lista
for numero in l:
    if numero == max(l):
        print(f"O maior numero é: {numero}")
#Numero menor na lista
for numero in l:
    if numero == min(l):
        print(f"O menor numero é: {numero}")


#Existe Numero repetido na lista
repetidos= False
for numero in l:
    if l.count(numero) > 1:
        repetidos= True
        break
print(f"Existem numeros repetidos na lista? {repetidos}")
#Soma dos numeros na lista
soma=0
for numero in l:
    soma += numero
print(f"A soma dos numeros é: {soma}")