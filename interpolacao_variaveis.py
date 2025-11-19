#formatacao com porcentagem (old style)
nome = "thiago"
idade = 18

dados = {"nome": nome, "idade": idade}

print("Ola me chamo %s e tenho %d anos" % (nome, idade))

#metodo format (new style)

print("Ola me chamo {} e tenho {} anos".format(nome, idade))
print("Ola me chamo {1} e tenho {0} anos".format(nome, idade))
print("Ola me chamo {nome} e tenho {idade} anos".format(nome=nome, idade=idade))
print("Ola me chamo {nome} e tenho {idade} anos".format(**dados))

#f-string (mais novo estilo)
print(f"Ola me chamo {nome} e tenho {idade} anos")

#formatar strings com f-string

preco = 49.90
print(f"O produto custa R$ {preco:0.2f}")
