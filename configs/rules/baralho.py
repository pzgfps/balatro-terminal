import random

from configs.rules.carta import Carta
from configs.config import VALORES, NAIPES


def criar_baralho():        # as 52 cartas (13 valores x 4 naipes), embaralhadas
    baralho = [Carta(valor, naipe) for naipe in NAIPES for valor in VALORES]
    random.shuffle(baralho)
    return baralho

def comprar_cartas(mao, baralho, tamanho_mao):      # compra até a mão ter tamanho_mao cartas (ou o baralho acabar)
    while len(mao) < tamanho_mao and len(baralho) > 0:
        mao.append(baralho.pop())    # tira do baralho e coloca na lista mao
