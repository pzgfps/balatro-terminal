from dataclasses import dataclass

from configs.rules.tipo_de_mao import identificar_mao, cartas_que_pontuam, fichas_da_carta, fichas_e_mult, mao_do_nivel

# Ordem da pontuação (igual ao jogo original):
#   1. fichas e mult da mão (com o nível dela)
#   2. cada carta que pontua, da esquerda pra direita: soma as fichas dela e ativa os coringas "por carta" (ex: +3 Mult por Ouros)
#   3. cada coringa, da esquerda pra direita: ativa o efeito normal (ex: +4 Mult, X3 Mult)
#   4. pontuação = fichas x mult


@dataclass
class Passo:                # um "passo" da pontuação, usado pela tela pra animar a jogada aos poucos
    texto: str              # o que aconteceu (ex: "+11 Fichas")
    fichas: int             # fichas DEPOIS desse passo
    mult: int               # mult DEPOIS desse passo
    carta: object = None    # carta que causou o passo (ou None)
    coringa: object = None  # coringa que causou o passo (ou None)


class Jogada:       # guarda tudo de uma jogada enquanto ela é pontuada. Os coringas mexem em fichas e mult por aqui
    def __init__(self, cartas, estado):
        self.cartas = cartas                                    # todas as cartas jogadas (na ordem da mão)
        self.nome = identificar_mao(cartas)                     # nome da mão (ex: "Par")
        self.nivel = estado.niveis[mao_do_nivel(self.nome)]
        self.pontuam = cartas_que_pontuam(cartas, self.nome)    # só as cartas que formam a mão
        self.descartes = estado.descartes                       # descartes que ainda sobram (alguns coringas usam)
        self.coringas = estado.coringas
        self.fichas, self.mult = fichas_e_mult(self.nome, self.nivel)
        self.passos = []

    # --- funções que as cartas e os coringas usam pra mexer na pontuação (cada uma anota um passo) ---

    def somar_fichas(self, valor, carta=None, coringa=None):
        self.fichas += valor
        self.anotar(f"+{valor} Fichas", carta, coringa)

    def somar_mult(self, valor, carta=None, coringa=None):
        self.mult += valor
        self.anotar(f"+{valor} Mult", carta, coringa)

    def multiplicar_mult(self, valor, carta=None, coringa=None):
        self.mult *= valor
        self.anotar(f"X{valor} Mult", carta, coringa)

    def anotar(self, texto, carta=None, coringa=None):
        if coringa is not None:
            texto = f"{coringa.nome}: {texto}"
        self.passos.append(Passo(texto, self.fichas, self.mult, carta, coringa))

    def total(self):
        return self.fichas * self.mult


def calcular_pontuacao(cartas, estado):     # recebe as cartas jogadas e devolve a Jogada já pontuada (com os passos)
    jogada = Jogada(cartas, estado)
    jogada.anotar(f"{jogada.nome} (nível {jogada.nivel})")

    for carta in jogada.pontuam:                    # passo 2: cartas que pontuam
        jogada.somar_fichas(fichas_da_carta(carta), carta=carta)
        for coringa in estado.coringas:
            coringa.ao_pontuar_carta(carta, jogada)

    for coringa in estado.coringas:                 # passo 3: efeito normal dos coringas
        coringa.efeito(jogada)

    return jogada
