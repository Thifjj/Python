#maisculo,minuscula e titulo
curso = "PhyThon"
print("Convertando a variavel curso: para maisculo, minusculo e titulo")
print(curso.upper())
print(curso.lower())
print(curso.title())

#Eliminando espacoes em branco
print("variavel curso: removendo espacoes em branco")
print(curso.strip())

#remove espacos em branco da esquerda ou direita
print(curso.lstrip())

print(curso.rstrip())

#juncoes e centralizacao
print("variavel curso: juntando e centralizando")
print(curso.center(10,"*"))

print(".".join(curso), end="-")


#fatiando a string
print(curso[0])
print(curso[:4])
print(curso[4:])
print(curso[1:4])
print(curso[1:4:2])
print(curso[:])
print(curso[::-1])


#string triplas ou multiplas linhas
nome = "thiago"
mensagem = f"""
    ola meu nome e {nome},
eu estou aprendendo python
 e estou gostando muito!
"""
print(mensagem)
