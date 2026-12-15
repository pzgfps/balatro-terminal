from configs.config import DINHEIRO_INICIAL, MAOS_INICIAIS, DESCARTES_INICIAIS, TAMANHO_MAO
from configs.mao import ordenar_mao
from configs.rules.baralho import criar_baralho, comprar_cartas
from configs.rules.blind import BLINDS
from configs.rules.carta import Carta
from configs.rules.coringa import criar_coringa, id_do_coringa
from configs.rules.tipo_de_mao import MAOS_COM_NIVEL


class Estado:       # guarda TUDO da partida num lugar só (as telas leem e mudam daqui, e o save grava isso no arquivo)
    def __init__(self):
        # --- partida inteira ---
        self.dinheiro = DINHEIRO_INICIAL
        self.blind_atual = 0                    # 0, 1 ou 2 (posição na lista BLINDS)
        self.coringas = []                      # coringas que o jogador tem (máximo MAX_CORINGAS)
        self.niveis = {nome: 1 for nome in MAOS_COM_NIVEL}     # nível de cada mão (sobe com os Planetas)
        self.fruta_destruida = False            # se a Fruta Frágil já sumiu (aí a Fruta Resistente pode aparecer na loja)
        self.fase = "selecao"                   # onde o jogador está: "selecao", "jogando" ou "loja"
        self.loja = None                        # itens da loja atual (guardados aqui pro save voltar na mesma loja)

        # --- blind atual ---
        self.pontos = 0
        self.fichas = 0
        self.mult = 0
        self.maos = MAOS_INICIAIS
        self.descartes = DESCARTES_INICIAIS
        self.baralho = []
        self.mao = []

    def blind(self):                # o dicionário do blind atual (nome, meta, recompensa, cor)
        return BLINDS[self.blind_atual]

    def iniciar_blind(self):        # começa um blind do zero: baralho novo e embaralhado, mãos e descartes cheios
        self.fase = "jogando"
        self.pontos = 0
        self.fichas = 0
        self.mult = 0
        self.maos = MAOS_INICIAIS
        self.descartes = DESCARTES_INICIAIS
        self.baralho = criar_baralho()
        self.mao = []
        self.comprar()

    def ir_para_loja(self):         # depois de vencer um blind: passa pro próximo e "zera" o que era do blind
        self.blind_atual += 1
        self.fase = "loja"
        self.loja = None
        self.pontos = 0
        self.fichas = 0
        self.mult = 0
        self.maos = MAOS_INICIAIS
        self.descartes = DESCARTES_INICIAIS
        self.baralho = []
        self.mao = []

    def comprar(self):              # completa a mão até 8 cartas e ordena (da carta mais alta pra mais baixa)
        comprar_cartas(self.mao, self.baralho, TAMANHO_MAO)
        ordenar_mao(self.mao)

    # ------------------------------------------------- save -------------------------------------------------#

    def para_dicionario(self):      # transforma o estado num dicionário simples (só texto e número), que dá pra gravar em JSON
        return {
            "dinheiro": self.dinheiro,
            "blind_atual": self.blind_atual,
            "coringas": [id_do_coringa(coringa) for coringa in self.coringas],
            "niveis": self.niveis,
            "fruta_destruida": self.fruta_destruida,
            "fase": self.fase,
            "loja": self.loja,
            "pontos": self.pontos,
            "maos": self.maos,
            "descartes": self.descartes,
            "baralho": [[carta.valor, carta.naipe] for carta in self.baralho],
            "mao": [[carta.valor, carta.naipe] for carta in self.mao],
        }

    @staticmethod
    def de_dicionario(dados):       # o contrário: monta um Estado a partir do dicionário lido do arquivo
        estado = Estado()
        estado.dinheiro = dados["dinheiro"]
        estado.blind_atual = dados["blind_atual"]
        estado.coringas = [criar_coringa(id_coringa) for id_coringa in dados["coringas"]]
        estado.niveis.update(dados["niveis"])
        estado.fruta_destruida = dados["fruta_destruida"]
        estado.fase = dados["fase"]
        estado.loja = dados["loja"]
        estado.pontos = dados["pontos"]
        estado.maos = dados["maos"]
        estado.descartes = dados["descartes"]
        estado.baralho = [Carta(valor, naipe) for valor, naipe in dados["baralho"]]
        estado.mao = [Carta(valor, naipe) for valor, naipe in dados["mao"]]
        return estado
