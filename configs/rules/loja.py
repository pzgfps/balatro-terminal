import random

from configs.config import ITENS_NA_LOJA, REROLL_INICIAL, PRECO_PLANETA, PESO_CORINGA, PESO_PLANETA, MAX_CORINGAS
from configs.rules.coringa import TODOS_CORINGAS, CoringaFrutaFragil, CoringaFrutaResistente, criar_coringa, id_do_coringa
from configs.rules.tipo_de_mao import MAOS_COM_NIVEL, AUMENTO_POR_NIVEL

# regras da loja (o desenho fica no assets/art/menu_compra.py)
# cada item é um dicionário simples pra poder ir pro save:
#   {"tipo": "coringa", "id": "CoringaDoPar"}   ou   {"tipo": "planeta", "mao": "Par"}   ou   None (já comprado)
# Planeta é consumível: é usado NA HORA da compra e sobe o nível de uma mão


def coringas_disponiveis(estado, itens):    # coringas que podem aparecer: o jogador não tem e não estão já na loja
    ja_tem = {id_do_coringa(coringa) for coringa in estado.coringas}
    na_loja = {item["id"] for item in itens if item and item["tipo"] == "coringa"}
    disponiveis = []
    for classe in TODOS_CORINGAS:
        if classe.__name__ in ja_tem or classe.__name__ in na_loja:
            continue
        if classe is CoringaFrutaResistente and not estado.fruta_destruida:    # só aparece depois que a Fruta Frágil sumiu
            continue
        if classe is CoringaFrutaFragil and estado.fruta_destruida:            # e a Frágil não volta mais
            continue
        disponiveis.append(classe)
    return disponiveis


def sortear_item(estado, itens):
    classes = coringas_disponiveis(estado, itens)
    chance_planeta = PESO_PLANETA / (PESO_PLANETA + PESO_CORINGA)
    if not classes or random.random() < chance_planeta:
        return {"tipo": "planeta", "mao": random.choice(MAOS_COM_NIVEL)}
    return {"tipo": "coringa", "id": random.choice(classes).__name__}


def sortear_itens(estado):
    itens = []
    for _ in range(ITENS_NA_LOJA):
        itens.append(sortear_item(estado, itens))
    return itens


def nova_loja(estado):
    return {"reroll": REROLL_INICIAL, "itens": sortear_itens(estado)}


# ----------------------------------------------- informações do item -----------------------------------------------#

def preco_do_item(item):
    if item["tipo"] == "planeta":
        return PRECO_PLANETA
    return criar_coringa(item["id"]).preco


def linhas_do_item(item, estado):       # textos que aparecem na caixa do item: (nome, tipo, descrição)
    if item["tipo"] == "planeta":
        nome = item["mao"]
        nivel = estado.niveis[nome]
        fichas, mult = AUMENTO_POR_NIVEL[nome]
        return nome, "Planeta", f"Nível {nivel} -> {nivel + 1}: +{fichas} Fichas e +{mult} Mult"
    coringa = criar_coringa(item["id"])
    return coringa.nome, "Coringa", coringa.descricao


# ---------------------------------------------------- ações ----------------------------------------------------#
# todas devolvem uma mensagem pra mostrar na tela

def comprar(estado, indice):
    item = estado.loja["itens"][indice]
    if item is None:
        return "Esse item já foi comprado."
    preco = preco_do_item(item)
    if estado.dinheiro < preco:
        return f"Dinheiro insuficiente (custa ${preco})."

    if item["tipo"] == "planeta":           # consumível: usa na hora
        estado.niveis[item["mao"]] += 1
        mensagem = f"{item['mao']} subiu para o nível {estado.niveis[item['mao']]}!"
    else:
        if len(estado.coringas) >= MAX_CORINGAS:
            return f"Você já tem {MAX_CORINGAS} coringas. Venda um (teclas 1 a {MAX_CORINGAS})."
        coringa = criar_coringa(item["id"])
        estado.coringas.append(coringa)
        mensagem = f"Comprou {coringa.nome}!"

    estado.dinheiro -= preco
    estado.loja["itens"][indice] = None
    return mensagem


def vender(estado, indice):
    coringa = estado.coringas.pop(indice)
    estado.dinheiro += coringa.preco_venda()
    return f"Vendeu {coringa.nome} por ${coringa.preco_venda()}."


def reroll(estado):
    preco = estado.loja["reroll"]
    if estado.dinheiro < preco:
        return f"Dinheiro insuficiente (reroll custa ${preco})."
    estado.dinheiro -= preco
    estado.loja["reroll"] += 1                  # cada reroll na mesma loja fica $1 mais caro
    estado.loja["itens"] = sortear_itens(estado)
    return "Novos itens na loja!"
