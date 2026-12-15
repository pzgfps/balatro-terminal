import WConio2 as W

from configs.config import (LARGURA_MENU_LATERAL, X_MENU_LATERAL, LARGURA_CARTA, ALTURA_CARTA, MAX_CORINGAS,
                            TAMANHO_MAO, VALORES, NAIPES)
from assets.art.base import escrever_em, tamanho_tela, caixa, quebrar_texto

# coisas de desenho que várias telas usam (coringas, cartas e mensagens)
# a tela é dividida assim:  | menu lateral |  área da direita (coringas em cima, o resto embaixo)  |

Y_CORINGAS = 1          # linha onde as caixas dos coringas começam; "Coringas (n/5)" e "Baralho" ficam logo abaixo delas
LARGURA_CORINGA = 15    # tamanho da caixa de cada coringa (em pé, como uma carta)
ALTURA_CORINGA = 10
ESPACO_CORINGA = 3      # espaço entre as caixas dos coringas
ESPACO_CARTAS = 3       # espaço entre uma carta e outra
ELEVACAO = 2            # quantas linhas a carta marcada sobe
MARGEM_MAO = 4          # linhas livres entre a mão e a linha de ajuda (diminui sozinha se o terminal for baixo)


def area_direita():     # devolve (x, largura) da área à direita do menu lateral
    largura, _ = tamanho_tela()
    x = X_MENU_LATERAL + LARGURA_MENU_LATERAL + 2
    return x, largura - x - 2

def fim_dos_coringas():     # primeira linha livre depois dos coringas (o +1 é a linha do "Coringas (n/5)")
    return Y_CORINGAS + ALTURA_CORINGA + 1

def mensagem(y, texto, texto_cor=W.WHITE):     # escreve um texto centralizado na área da direita (apaga o que tinha antes)
    x, largura = area_direita()
    escrever_em(x, y, texto[:largura].center(largura), texto_cor)

def ajuda(texto):           # linha de ajuda com as teclas, embaixo de tudo
    mensagem(tamanho_tela()[1] - 2, texto, W.DARKGRAY)


# ---------------------------------------------------- Coringas ----------------------------------------------------#

def posicoes_coringas():    # x de cada caixa de coringa (a fileira fica centralizada na área da direita)
    x, largura = area_direita()
    total = MAX_CORINGAS * LARGURA_CORINGA + (MAX_CORINGAS - 1) * ESPACO_CORINGA
    inicio = x + (largura - total) // 2
    return [inicio + i * (LARGURA_CORINGA + ESPACO_CORINGA) for i in range(MAX_CORINGAS)]

def desenhar_coringas(estado, venda=False, destaque=None):
    """Desenha a fileira de coringas do jogador e, embaixo dela, quantos coringas ele tem e quantas cartas sobram no baralho.
    venda=True mostra o preço de venda e a tecla de cada um (na loja). destaque = coringa que fica com o fundo claro."""
    xs = posicoes_coringas()
    interno = LARGURA_CORINGA - 2               # largura do texto dentro da caixa (tira as duas bordas)
    for i in range(MAX_CORINGAS):
        if i < len(estado.coringas):
            coringa = estado.coringas[i]
            linhas = quebrar_texto(coringa.nome, interno, 2) + [""] + quebrar_texto(coringa.descricao, interno, 3)
            caixa(xs[i], Y_CORINGAS, LARGURA_CORINGA, ALTURA_CORINGA, linhas, W.WHITE,
                  topo=f"${coringa.preco_venda()}" if venda else None,
                  base=f"[{i + 1}] vender" if venda else None,
                  selecionado=(coringa is destaque))
        else:
            caixa(xs[i], Y_CORINGAS, LARGURA_CORINGA, ALTURA_CORINGA, ["vazio"], W.DARKGRAY)

    # embaixo da fileira: "Coringas (n/5)" alinhado com o primeiro coringa e "Baralho: n/52" com o último
    largura = xs[-1] + LARGURA_CORINGA - xs[0]
    titulo = f"Coringas ({len(estado.coringas)}/{MAX_CORINGAS})"
    baralho = f"Baralho: {len(estado.baralho)}/{len(VALORES) * len(NAIPES)}" if estado.baralho else ""
    escrever_em(xs[0], Y_CORINGAS + ALTURA_CORINGA, titulo + baralho.rjust(largura - len(titulo)))


# ----------------------------------------------------- Cartas -----------------------------------------------------#

def cor_da_carta(carta):        # copas e ouros em vermelho, espadas e paus em branco
    return W.LIGHTRED if carta.naipe in ("copas", "ouros") else W.WHITE

def desenhar_carta(carta, x, y, apagada=False):     # apagada = cinza escuro (ex: carta jogada que não pontuou)
    texto_cor = W.DARKGRAY if apagada else cor_da_carta(carta)
    for i, linha in enumerate(carta.linhas()):
        escrever_em(x, y + i, linha, texto_cor)

def posicoes_cartas(quantidade):    # x de cada carta para elas ficarem centralizadas na área da direita
    x, largura = area_direita()
    total = quantidade * LARGURA_CARTA + (quantidade - 1) * ESPACO_CARTAS
    inicio = x + (largura - total) // 2
    return [inicio + i * (LARGURA_CARTA + ESPACO_CARTAS) for i in range(quantidade)]

def posicoes_mao():                 # as 8 posições da mão são sempre as mesmas (as cartas não "pulam" quando falta alguma)
    return posicoes_cartas(TAMANHO_MAO)
