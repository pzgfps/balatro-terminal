import WConio2 as W

from configs.config import DINHEIRO_POR_MAO, JUROS_A_CADA, JUROS_MAXIMO

# a rodada única tem 3 desafios (blinds). Para vencer cada um é preciso fazer a "meta" de pontos com as mãos que tem
BLINDS = [
    {"nome": "Blind Pequeno", "meta": 300, "recompensa": 3, "cor": W.LIGHTBLUE},
    {"nome": "Blind Grande",  "meta": 450, "recompensa": 4, "cor": W.YELLOW},
    {"nome": "Blind Chefe",   "meta": 600, "recompensa": 5, "cor": W.LIGHTRED},
]


def calcular_recompensa(blind, maos_restantes, dinheiro):
    """Devolve a lista do que o jogador ganha ao vencer o blind: [(texto, valor), ...].
    Os juros são calculados com o dinheiro que o jogador tinha ANTES de receber a recompensa."""
    juros = min(dinheiro // JUROS_A_CADA, JUROS_MAXIMO)
    return [
        ("Blind derrotado", blind["recompensa"]),
        (f"Mãos restantes ({maos_restantes}x ${DINHEIRO_POR_MAO})", maos_restantes * DINHEIRO_POR_MAO),
        (f"Juros ($1 a cada ${JUROS_A_CADA}, máx. ${JUROS_MAXIMO})", juros),
    ]
