def exibir_mensagem(nome):
    print(f"Olá, {nome}! Bem-vindo ao mundo das funções em Python.")
    
def exibir_mensagem2(nome = "Usuário"):
    print(f"Olá, {nome}! Bem-vindo ao mundo das funções em Python.")
    
exibir_mensagem("Guilherme")
exibir_mensagem2(nome = "Guilherme")

def calcular(numeros):
    soma = sum(numeros)
    media = soma / len(numeros)
    return soma, media

def exibir_poema(data_extenso, *lista, **dicionario):
    texto = "\n".join(lista)
    meta_dados = "\n".join([f"{chave.title()}: {valor}" for chave, valor in dicionario.items()])
    msg = f"{data_extenso}\n\n{texto}\n\n{meta_dados}"
    print(msg)
    
exibir_poema(
    "25 de Dezembro de 2023",
    "No meio do caminho tinha uma pedra",
    "Tinha uma pedra no meio do caminho",
    autor="Carlos Drummond de Andrade",
    obra="No meio do caminho"
)