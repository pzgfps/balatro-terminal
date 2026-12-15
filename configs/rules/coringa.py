import random

from configs.rules.tipo_de_mao import contem_par, contem_trinca, contem_sequencia, contem_flush

# Como funciona um coringa:
#   - ao_pontuar_carta(carta, jogada): chamado para CADA carta que pontua (ex: +3 Mult por carta de Ouros)
#   - efeito(jogada): chamado uma vez, depois das cartas (ex: +4 Mult)
#   - fim_do_blind(estado): chamado quando o jogador vence um blind. Devolve True se o coringa se destruiu
# Para mexer na pontuação use jogada.somar_fichas(), jogada.somar_mult() ou jogada.multiplicar_mult(), sempre passando coringa=self
# A "jogada" (pontuacao.py) também tem: jogada.cartas (todas as jogadas), jogada.pontuam, jogada.nome, jogada.descartes e jogada.coringas


class Coringa:      # o "molde" de todos os coringas: cada coringa herda dessa classe e sobrescreve o que precisar
    nome = ""
    descricao = ""
    preco = 0

    def preco_venda(self):              # vende pela metade do preço (no mínimo $1)
        return max(1, self.preco // 2)

    def ao_pontuar_carta(self, carta, jogada):
        pass                            # por padrão não faz nada (cada coringa só sobrescreve o que usa)

    def efeito(self, jogada):
        pass

    def fim_do_blind(self, estado):
        return False


# -------------------------------------------------- +Mult simples --------------------------------------------------#

class CoringaSimples(Coringa):
    nome = "Coringa"
    descricao = "+4 Mult"
    preco = 2

    def efeito(self, jogada):
        jogada.somar_mult(4, coringa=self)          # soma 4 no mult (+4 Mult, nao multiplica)

class CoringaMultSorteado(Coringa):
    nome = "Mult Sorteado"
    descricao = "+0 a +23 Mult (sorteado)"
    preco = 4

    def efeito(self, jogada):
        jogada.somar_mult(random.randint(0, 23), coringa=self)      # sorteia de 0 a 23 (os dois entram), muda a cada jogada

class CoringaMaoCurta(Coringa):
    nome = "Mão Curta"
    descricao = "+20 Mult se jogar até 3 cartas"
    preco = 5

    def efeito(self, jogada):
        if len(jogada.cartas) <= 3:
            jogada.somar_mult(20, coringa=self)

class CoringaSemDescartes(Coringa):
    nome = "Sem Descartes"
    descricao = "+15 Mult com 0 descartes"
    preco = 5

    def efeito(self, jogada):
        if jogada.descartes == 0:           # so funciona quando o jogador nao tem mais nenhum descarte
            jogada.somar_mult(15, coringa=self)

class CoringaColetivo(Coringa):
    nome = "Coringa Coletivo"
    descricao = "+3 Mult por coringa que você tem"
    preco = 4

    def efeito(self, jogada):
        jogada.somar_mult(3 * len(jogada.coringas), coringa=self)  # conta ele mesmo também


# ---------------------------------------- Bônus quando a mão TEM uma combinação ----------------------------------------#

class CoringaDoPar(Coringa):
    nome = "Coringa do Par"
    descricao = "+8 Mult se jogar um Par"
    preco = 3

    def efeito(self, jogada):
        if contem_par(jogada.cartas):       # Dois Pares, Trinca, Full House e Quadra também têm um Par
            jogada.somar_mult(8, coringa=self)

class CoringaDaTrinca(Coringa):
    nome = "Coringa da Trinca"
    descricao = "+12 Mult se jogar uma Trinca"
    preco = 4

    def efeito(self, jogada):
        if contem_trinca(jogada.cartas):
            jogada.somar_mult(12, coringa=self)

class CoringaDaSequencia(Coringa):
    nome = "Coringa da Sequência"
    descricao = "+12 Mult se jogar uma Sequência"
    preco = 4

    def efeito(self, jogada):
        if contem_sequencia(jogada.cartas):
            jogada.somar_mult(12, coringa=self)

class CoringaDoFlush(Coringa):
    nome = "Coringa do Flush"
    descricao = "+10 Mult se jogar um Flush"
    preco = 4

    def efeito(self, jogada):
        if contem_flush(jogada.cartas):
            jogada.somar_mult(10, coringa=self)

class CoringaFichasDoPar(Coringa):
    nome = "Fichas do Par"
    descricao = "+50 Fichas se jogar um Par"
    preco = 3

    def efeito(self, jogada):
        if contem_par(jogada.cartas):
            jogada.somar_fichas(50, coringa=self)

class CoringaFichasDaTrinca(Coringa):
    nome = "Fichas da Trinca"
    descricao = "+100 Fichas se jogar uma Trinca"
    preco = 4

    def efeito(self, jogada):
        if contem_trinca(jogada.cartas):
            jogada.somar_fichas(100, coringa=self)

class CoringaDescartesGuardados(Coringa):
    nome = "Descartes Guardados"
    descricao = "+30 Fichas por descarte restante"
    preco = 5

    def efeito(self, jogada):
        if jogada.descartes > 0:
            jogada.somar_fichas(30 * jogada.descartes, coringa=self)


# ---------------------------------------------- Bônus por carta que pontua ----------------------------------------------#

class CoringaDeNaipe(Coringa):      # molde dos 4 coringas de naipe: +3 Mult para cada carta do naipe que pontuar
    naipe = ""
    preco = 5

    def ao_pontuar_carta(self, carta, jogada):
        if carta.naipe == self.naipe:
            jogada.somar_mult(3, carta=carta, coringa=self)

class CoringaDeOuros(CoringaDeNaipe):
    nome = "Coringa de Ouros"
    descricao = "+3 Mult por carta de Ouros"
    naipe = "ouros"

class CoringaDeCopas(CoringaDeNaipe):
    nome = "Coringa de Copas"
    descricao = "+3 Mult por carta de Copas"
    naipe = "copas"

class CoringaDeEspadas(CoringaDeNaipe):
    nome = "Coringa de Espadas"
    descricao = "+3 Mult por carta de Espadas"
    naipe = "espadas"

class CoringaDePaus(CoringaDeNaipe):
    nome = "Coringa de Paus"
    descricao = "+3 Mult por carta de Paus"
    naipe = "paus"

class CoringaFichasDasFiguras(Coringa):
    nome = "Fichas das Figuras"
    descricao = "+30 Fichas por J, Q ou K"
    preco = 4

    def ao_pontuar_carta(self, carta, jogada):
        if carta.valor in ("J", "Q", "K"):
            jogada.somar_fichas(30, carta=carta, coringa=self)


# ------------------------------------------- Coringas que podem se destruir -------------------------------------------#

class CoringaFrutaFragil(Coringa):
    nome = "Fruta Frágil"
    descricao = "+15 Mult; 1 em 6 de sumir"
    preco = 5

    def efeito(self, jogada):
        jogada.somar_mult(15, coringa=self)

    def fim_do_blind(self, estado):
        if random.randint(1, 6) == 1:       # 1 chance em 6 de se destruir quando o blind acaba
            estado.fruta_destruida = True   # a partir daí a Fruta Resistente pode aparecer na loja
            return True
        return False

class CoringaFrutaResistente(Coringa):
    nome = "Fruta Resistente"
    descricao = "X3 Mult; 1 em 1000 de sumir"
    preco = 4

    def efeito(self, jogada):
        jogada.multiplicar_mult(3, coringa=self)    # MULTIPLICA o mult por 3, por isso cresce bem mais rapido que os de somar

    def fim_do_blind(self, estado):
        return random.randint(1, 1000) == 1


# ------------------------------------------------------ Lista ------------------------------------------------------#

TODOS_CORINGAS = [
    CoringaSimples, CoringaMultSorteado, CoringaMaoCurta, CoringaSemDescartes, CoringaColetivo,
    CoringaDoPar, CoringaDaTrinca, CoringaDaSequencia, CoringaDoFlush,
    CoringaFichasDoPar, CoringaFichasDaTrinca, CoringaDescartesGuardados,
    CoringaDeOuros, CoringaDeCopas, CoringaDeEspadas, CoringaDePaus, CoringaFichasDasFiguras,
    CoringaFrutaFragil, CoringaFrutaResistente,
]

CORINGAS_POR_ID = {classe.__name__: classe for classe in TODOS_CORINGAS}    # pra achar a classe pelo nome (usado no save)

def criar_coringa(id_coringa):          # ex: criar_coringa("CoringaDoPar") devolve um CoringaDoPar()
    return CORINGAS_POR_ID[id_coringa]()

def id_do_coringa(coringa):             # o contrário: CoringaDoPar() -> "CoringaDoPar"
    return type(coringa).__name__
