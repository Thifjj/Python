#declaracao de listas
frutas = ["maçã", "banana", "laranja", "uva"]
print(frutas)

print(frutas[0])
print(frutas[-1])
print(frutas[1:3])
#fatiar lista e como fatiar strings 

letras = list("python")
print(letras)

numeros = list(range(0, 30))
print(numeros)
carro = ["Ferrari", "F8", 4200000, 2023, 2900, "Sao paulo", "Vermelho"]
print(carro)


matriz = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
print(matriz[0])
print(matriz[0][1])

#percorrendo listas

for indice, fruta in enumerate(frutas):
    print(indice, fruta)
    
#filtragem em listas

pares = []

for numero in numeros:
    if numero % 2 == 0:
        pares.append(numero)
        
#compreensao de listas
pares = [numero for numero in numeros if numero % 2 == 0]


#Metodos de listas

#insere no fim (append) somente coloca um elemento
pares.append(34)

#clear limpa a lista
#pares.clear()

#copy cria uma copia da lista
lista = pares.copy()

lista[0] = 7

print (pares)
print (lista)

#count conta quantas vezes um elemento aparece na lista
pares.count(2)

#extend adiciona elementos
impares = [1, 3, 5, 7, 9]

pares.extend(impares, 15,15)

#index retorna o indice do elemento que voce passar e o primeiro que aparecer na lista caso tenha repetidos
print(pares.index(2))

#pop remove o ultimo elemento da lista e retorna ele ou voce pode botar o index que deseja remover
ultimo = pares.pop()
print(ultimo)

#sort ordena a lista
pares.sort() #crescente
pares.sort(reverse=True) #decrescente
#outra forma de ordenar lista
frutas.sort(key=lambda x: len(x), reverse=True) #decrescente e ordena pelo tamanho da string

#sorted retorna uma nova lista ordenada sem modificar a original (outra maneira de fazer o sort)
a = sorted(frutas, key=lambda x: len(x), reverse=True)