from configs.config import VALORES, NAIPES, MAX_JOGADAS

# funções da mão do jogador (as cartas que ele está segurando)


def ordenar_mao(mao):       # ordena pelo valor (A, K, Q... 2); cartas de mesmo valor ficam na ordem dos naipes
    mao.sort(key=lambda carta: (-VALORES.index(carta.valor), NAIPES.index(carta.naipe)))   # o - deixa a carta mais alta primeiro


def alternar_selecao(carta, selecionadas):
    """Marca a carta se ela não estiver marcada e desmarca se estiver.
    Devolve uma mensagem de erro, ou "" se deu certo."""
    if carta in selecionadas:
        selecionadas.remove(carta)
        return ""
    if len(selecionadas) >= MAX_JOGADAS:
        return f"Você só pode escolher até {MAX_JOGADAS} cartas."
    selecionadas.append(carta)
    return ""


def tirar_da_mao(mao, cartas):      # tira as cartas jogadas/descartadas da mão e devolve elas na ordem em que estavam na mão
    tiradas = [carta for carta in mao if carta in cartas]
    for carta in tiradas:
        mao.remove(carta)
    return tiradas
