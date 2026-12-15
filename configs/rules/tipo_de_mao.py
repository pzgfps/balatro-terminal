from collections import Counter

from configs.config import VALORES

MAOS = {                                   #um dicionario que é acessado pelo nome da jogada e devolve o número de fichas e o mult que ela pontua (no nível 1)
    "Carta Alta":     (5, 1),
    "Par":            (10, 2),
    "Dois Pares":     (20, 2),
    "Trinca":         (30, 3),
    "Sequência":      (30, 4),
    "Flush":          (35, 4),
    "Full House":     (40, 4),
    "Quadra":         (60, 7),
    "Straight Flush": (100, 8),
    "Royal Flush":    (100, 8)
}

AUMENTO_POR_NIVEL = {                      # quanto cada mão ganha (fichas, mult) a cada nível que sobe com um Planeta
    "Carta Alta":     (10, 1),
    "Par":            (15, 1),
    "Dois Pares":     (20, 1),
    "Trinca":         (20, 2),
    "Sequência":      (30, 3),
    "Flush":          (15, 2),
    "Full House":     (25, 2),
    "Quadra":         (30, 3),
    "Straight Flush": (40, 4),
    "Royal Flush":    (40, 4)
}

# mãos que têm nível próprio (o Royal Flush é só um Straight Flush com as cartas mais altas, então usa o nível dele)
MAOS_COM_NIVEL = [nome for nome in MAOS if nome != "Royal Flush"]


def mao_do_nivel(nome):         # devolve de qual mão o nível deve ser lido
    if nome == "Royal Flush":
        return "Straight Flush"
    return nome

def fichas_e_mult(nome, nivel):     # fichas e mult de uma mão já contando o nível dela
    fichas, mult = MAOS[nome]
    mais_fichas, mais_mult = AUMENTO_POR_NIVEL[nome]
    return fichas + mais_fichas * (nivel - 1), mult + mais_mult * (nivel - 1)


# ---------------------------------------------- Fichas de cada carta ----------------------------------------------#

def fichas_da_carta(carta):     # 2 a 10 valem o próprio número, J, Q e K valem 10 e o Ás vale 11
    if carta.valor == "A":
        return 11
    if carta.valor in ("J", "Q", "K"):
        return 10
    return int(carta.valor)


# ---------------------------------------------- Identificar a mão ------------------------------------------------#
# cada funcao is_ confere se as cartas formam EXATAMENTE aquela mao (ex: um Full House nao conta como Par nem como Trinca)

def contar_repeticoes(cartas):      # conta quantas vezes cada valor aparece nas cartas e devolve so as quantidades
    contagem = Counter(carta.valor for carta in cartas)     # o Counter cria um dicionario, ex: tres Reis e dois 6 -> {"K": 3, "6": 2}
    return list(contagem.values())                          # pega so as quantidades, ex: [3, 2] (o valor da carta nao importa, so quantas vezes repete)

def is_par(cartas):
    repeticoes = contar_repeticoes(cartas)
    return repeticoes.count(2) == 1 and 3 not in repeticoes     # tem um (e so um) valor repetido 2 vezes, e nao é Full House (que tem um 3)

def is_dois_pares(cartas):
    repeticoes = contar_repeticoes(cartas)
    return repeticoes.count(2) == 2                             # dois valores diferentes repetidos 2 vezes cada

def is_trinca(cartas):
    repeticoes = contar_repeticoes(cartas)
    return 3 in repeticoes and 2 not in repeticoes              # tem um valor repetido 3 vezes e nao tem par junto (se tivesse seria Full House)

def is_full_house(cartas):
    repeticoes = contar_repeticoes(cartas)
    return 3 in repeticoes and 2 in repeticoes                  # uma trinca e um par juntos

def is_quadra(cartas):
    repeticoes = contar_repeticoes(cartas)
    return 4 in repeticoes                                      # um valor repetido 4 vezes (a quinta carta, se tiver, nao importa)

def is_flush(cartas):
    if len(cartas) != 5:      #um flush deve ter 5 cartas
      return False

    naipe = cartas[0].naipe
    for carta in cartas:
        if carta.naipe != naipe:
          return False
    return True

def is_sequencia(cartas):
    if len(cartas) != 5:      #uma sequencia deve ter 5 cartas
      return False

    posicoes = []           #criando uma lista das cartas ordenadas
    for carta in cartas:
        posicoes.append(VALORES.index(carta.valor))   #retorna o indice da carta
    posicoes.sort()

    if posicoes == [0, 1, 2, 3, 12]:        # A-2-3-4-5 (o Ás contando como 1)
        return True

    for i in range(1, 5):
        if posicoes[i] != posicoes[i - 1] + 1:#se o numero anterior nao é igual ao numero referente - 1 ele retorna falso
            return False
    return True

def is_straight_flush(cartas):
    return is_flush(cartas) and is_sequencia(cartas)            # as duas coisas ao mesmo tempo: mesmo naipe e em sequencia

def is_royal_flush(cartas):
    if not is_straight_flush(cartas):                           # primeiro tem que ser um Straight Flush
        return False
    valores = {carta.valor for carta in cartas}                 # as {} criam um conjunto com os valores das cartas (sem ordem)
    return valores == {"10", "J", "Q", "K", "A"}                # e os valores tem que ser exatamente esses (a sequencia mais alta)

def identificar_mao(cartas):    # recebe as cartas jogadas e devolve o NOME da mao (o mesmo nome que esta no dicionario MAOS)
    if len(cartas) == 0:        # sem cartas nao tem mao
        return None

    # a ordem importa: vai da mao mais forte pra mais fraca. Assim um Straight Flush nao é confundido com um Flush ou com uma Sequência
    if is_royal_flush(cartas):
        return "Royal Flush"
    if is_straight_flush(cartas):
        return "Straight Flush"
    if is_quadra(cartas):
        return "Quadra"
    if is_full_house(cartas):
        return "Full House"
    if is_flush(cartas):
        return "Flush"
    if is_sequencia(cartas):
        return "Sequência"
    if is_trinca(cartas):
        return "Trinca"
    if is_dois_pares(cartas):
        return "Dois Pares"
    if is_par(cartas):
        return "Par"
    return "Carta Alta"         # se nenhuma das de cima deu certo, sobrou a Carta Alta (por isso ela nao precisa de uma funcao is_)


# ------------------------------------------ Quais cartas pontuam -------------------------------------------------#

def cartas_que_pontuam(cartas, nome):   # só as cartas que FORMAM a mão somam fichas (ex: no Par K-K-3-7-9 só os dois K pontuam)
    if nome in ("Sequência", "Flush", "Full House", "Straight Flush", "Royal Flush"):
        return list(cartas)                                     # essas mãos usam as 5 cartas
    if nome == "Carta Alta":
        maior = max(cartas, key=lambda carta: VALORES.index(carta.valor))
        return [maior]                                          # só a carta mais alta pontua
    contagem = Counter(carta.valor for carta in cartas)
    return [carta for carta in cartas if contagem[carta.valor] >= 2]    # Par, Dois Pares, Trinca e Quadra: só as cartas repetidas


# --------------------------------- "A mão TEM um Par?" (usado pelos coringas) ------------------------------------#
# diferente das is_, aqui uma mão maior também conta (ex: um Full House TEM uma Trinca e TEM um Par)

def contem_par(cartas):
    return max(contar_repeticoes(cartas), default=0) >= 2

def contem_trinca(cartas):
    return max(contar_repeticoes(cartas), default=0) >= 3

def contem_sequencia(cartas):
    return is_sequencia(cartas)

def contem_flush(cartas):
    return is_flush(cartas)
