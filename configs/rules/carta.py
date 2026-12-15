from dataclasses import dataclass


@dataclass
class Carta:
    valor: str                      # 2, 3, 4, 5, 6, 7, 8, 9, 10, J, Q, K, A
    naipe: str                      # espadas, copas, ouros, paus

    def linhas(self):               # devolve o desenho da carta linha por linha (assim dá pra desenhar uma do lado da outra)
        return CARTAS[(self.valor, self.naipe)]


#----------------------------------------------------------------------------------------------------------------------#
                        # Moldes das cartas: 11 de largura x 8 de altura (o tamanho fica no config.py)
# Cada valor tem UM molde e o "*" é trocado pelo símbolo do naipe, então são 13 desenhos em vez de 52.
# A letra no canto de baixo é o valor "de cabeça pra baixo" (Z = 2, E = 3, h = 4...), como numa carta de verdade.

MOLDES = {
    "2": [
        r" _________ ",
        r"|2        |",
        r"|    *    |",
        r"|         |",
        r"|         |",
        r"|         |",
        r"|    *    |",
        r"|________Z|",
    ],
    "3": [
        r" _________ ",
        r"|3        |",
        r"|    *    |",
        r"|         |",
        r"|    *    |",
        r"|         |",
        r"|    *    |",
        r"|________E|",
    ],
    "4": [
        r" _________ ",
        r"|4        |",
        r"| *     * |",
        r"|         |",
        r"|         |",
        r"|         |",
        r"| *     * |",
        r"|________h|",
    ],
    "5": [
        r" _________ ",
        r"|5        |",
        r"| *     * |",
        r"|         |",
        r"|    *    |",
        r"|         |",
        r"| *     * |",
        r"|________S|",
    ],
    "6": [
        r" _________ ",
        r"|6        |",
        r"| *     * |",
        r"|         |",
        r"| *     * |",
        r"|         |",
        r"| *     * |",
        r"|________9|",
    ],
    "7": [
        r" _________ ",
        r"|7        |",
        r"| *     * |",
        r"|    *    |",
        r"| *     * |",
        r"|         |",
        r"| *     * |",
        r"|________L|",
    ],
    "8": [
        r" _________ ",
        r"|8        |",
        r"| *     * |",
        r"|    *    |",
        r"| *     * |",
        r"|    *    |",
        r"| *     * |",
        r"|________8|",
    ],
    "9": [
        r" _________ ",
        r"|9        |",
        r"| *     * |",
        r"| *     * |",
        r"|    *    |",
        r"| *     * |",
        r"| *     * |",
        r"|________6|",
    ],
    "10": [
        r" _________ ",
        r"|10       |",
        r"| *     * |",
        r"| *  *  * |",
        r"|         |",
        r"| *  *  * |",
        r"| *     * |",
        r"|_______0I|",
    ],
    "J": [
        r" _________ ",
        r"|J        |",
        r"| .-----. |",
        r"| |  ww | |",
        r"| |  {) | |",
        r"| | (*)%| |",
        r"| '-----' |",
        r"|________[|",
    ],
    "Q": [
        r" _________ ",
        r"|Q        |",
        r"| .-----. |",
        r"| | www | |",
        r"| | %{(%| |",
        r"| |%(*)%| |",
        r"| '-----' |",
        r"|________O|",
    ],
    "K": [
        r" _________ ",
        r"|K        |",
        r"| .-----. |",
        r"| | WWW | |",
        r"| | {o) | |",
        r"| |(*)%%| |",
        r"| '-----' |",
        r"|________>|",
    ],
    "A": [
        r" _________ ",
        r"|A        |",
        r"|         |",
        r"|         |",
        r"|    *    |",
        r"|         |",
        r"|         |",
        r"|________V|",
    ],
}

SIMBOLOS = {"espadas": "♠", "copas": "♥", "ouros": "♦", "paus": "♣"}

# monta as 52 cartas: CARTAS[("2", "espadas")] é o desenho do 2 de espadas. A chave é uma tupla (valor, naipe),
# como se fossem duas chaves primárias no contexto de banco de dados. Isso se chama HashMap ou dicionário (no Python)
CARTAS = {}
for valor, molde in MOLDES.items():
    for naipe, simbolo in SIMBOLOS.items():
        CARTAS[(valor, naipe)] = [linha.replace("*", simbolo) for linha in molde]
