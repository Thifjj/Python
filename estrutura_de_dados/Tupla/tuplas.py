frutas = ("maçã", "banana", "laranja", "uva", "pera")
letras = tuple("python")
numeros = tuple(range(0, 30))
carro = ("Ferrari", "F8", 4200000, 2023)

#lendo uma tupla igual listas
frutas[0]

matrizTupla = (
    (1, 2, 3),
    (4, 5, 6),
    (7, 8, 9)
)
matrizTupla[0]
matrizTupla[0][1]

#existe como acessar igual strings e listas
frutas[1:3]

#tupla voce nao pode modificar, adicionar ou remover elementos

#percorrer elementos da tupla
for fruta in frutas:
    print(fruta)
    
#pode usar o enumerate
for indice, fruta in enumerate(frutas):
    print(indice, fruta)  
    
#metodos de tuplas

#count()
frutas.count("maçã") # conta quantas vezes o elemento aparece na tupla

#index()
frutas.index("banana") # retorna o indice do elemento passado como parametro

#len()
len(frutas) # retorna o tamanho da tupla
