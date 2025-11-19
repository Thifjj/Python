#sets/conjuntos nao possui numeros repetidos
set([1, 2, 3, 4, 5, 5, 6])
set("banana")

conjunto = {1, 2, 3, 4, 5, 5, 6}
print(conjunto)  # saída: {1, 2, 3, 4, 5, 6}

#nao possuem indexacao entao temos que converter para uma lista

conjuntoLista = list(conjunto)
print(conjuntoLista[0])  # saída: 1 (ou outro número, a ordem não é garantida)

#consigo iterar sobre os elementos do conjunto
for index, numero in enumerate(conjunto):
    print(numero, index)
    
#metodos de conjuntos (sets)
conjuntoA = {1, 2, 3, 4, 5}
conjuntoB = {4, 5, 6, 7, 8}
#adicionar elementos
conjuntoA.add(6)
#remover elementos
conjuntoA.remove(6)
#uniao de conjuntos
uniao = conjuntoA.union(conjuntoB)
#intersecao de conjuntos
intersecao = conjuntoA.intersection(conjuntoB)
#diferenca de conjuntos
diferenca = conjuntoA.difference(conjuntoB)
#verifica se um elemento esta no conjunto
existe = 3 in conjuntoA  # True
#verifica se um conjunto e subconjunto de outro
subconjunto = {1, 2}
is_subconjunto = subconjunto.issubset(conjuntoA)  # True
#verifica se um conjunto e superconjunto de outro
is_superconjunto = conjuntoA.issuperset(subconjunto)  # True

#verifica se dois conjuntos sao disjuntos (nao possuem elementos em comum)
disjuntos = conjuntoA.isdisjoint(conjuntoB)  # False

#clear limpa o conjunto
conjuntoA.clear()

#copy cria uma copia do conjunto
conjuntoC = conjuntoB.copy()

#discard remove um elemento se existir, se nao existir nao gera erro
conjuntoB.discard(10)  # nao gera erro

#pop remove e retorna um elemento aleatorio do conjunto
elemento_removido = conjuntoB.pop()
print(elemento_removido)

#remove remove um elemento, se nao existir gera erro!
conjuntoB.remove(7)

#len retorna o tamanho do conjunto
tamanho = len(conjuntoB)

#in verifica se um elemento esta no conjunto
existe = 5 in conjuntoB  # True