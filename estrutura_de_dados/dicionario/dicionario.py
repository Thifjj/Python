#dicionarios

meu_dicionario = {
    "nome": "João",
    "idade": 30,
    "cidade": "São Paulo"
}
pessoa = dict(nome="Maria", idade=25, cidade="Rio de Janeiro")
pessoa["telefone"] = "1234-5678"

#acessar valores
print(meu_dicionario["nome"])  # saída: João
#mudando valor
meu_dicionario["idade"] = 31


contatos = {
    "chama@gmail.com": {"nome : guilherme"},
    "tyn@gmail.com": {"nome" : "drop"}
}

print(contatos["chama@gmail.com"]["nome"])  # saída: guilherme


for chave in meu_dicionario:
    print(chave, meu_dicionario[chave])
for chave, valor in meu_dicionario.items():
    print(chave, valor)
    
#metodos do dicionario
#clear() limpa o dicionario
meu_dicionario.clear()
#copy() cria uma copia do dicionario
dicionario_copia = meu_dicionario.copy()
#get() acessa um valor pela chave, se nao existir retorna None ou valor padrao
nome = meu_dicionario.get("nome", "Chave não encontrada")
#items() retorna uma lista de tuplas (chave, valor)
itens = meu_dicionario.items()
#keys() retorna uma lista com as chaves do dicionario
chaves = meu_dicionario.keys()
#pop() remove um item pela chave e retorna o valor
idade = meu_dicionario.pop("idade", "Chave não encontrada")
#popitem() remove e retorna o ultimo item adicionado
ultimo_item = meu_dicionario.popitem()
#update() atualiza o dicionario com outro dicionario
meu_dicionario.update({"cidade": "Rio de Janeiro", "telefone": "9876-5432"})
#values() retorna uma lista com os valores do dicionario
valores = meu_dicionario.values()
#fromkeys() cria um dicionario a partir de uma lista de chaves
novas_chaves = ["endereco", "cep"]
novo_dicionario = dict.fromkeys(novas_chaves, "valor padrão")
#len() retorna o tamanho do dicionario
tamanho = len(meu_dicionario)
#setdefault() retorna o valor da chave, se nao existir adiciona a chave com o valor padrao
cidade = meu_dicionario.setdefault("cidade", "São Paulo")
#values() retorna uma lista com os valores do dicionario
valores = meu_dicionario.values()

#in verifica se uma chave existe no dicionario
existe = "nome" in meu_dicionario  # True

#count 
contatos.count("chama@gmail.com") # conta quantas vezes o elemento aparece no dicionario

#del deleta um item do dicionario pela chave
del meu_dicionario["telefone"]