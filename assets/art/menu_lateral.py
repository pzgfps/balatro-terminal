import WConio2 as W

from configs.config import LARGURA_MENU_LATERAL, X_MENU_LATERAL, Y_MENU_LATERAL
from configs.rules.blind import BLINDS
from assets.art.base import escrever_em, tamanho_tela

# ----------------------------------------------Função desenhar menu lateral---------------------------------------------------#

# pedaços fixos do menu lateral (o tamanho vem do config.py)
BORDA_SUPERIOR_MENU = "╔" + "═" * (LARGURA_MENU_LATERAL - 2) + "╗"   # - 2 porque os cantos já ocupam 2 espaços
BORDA_INFERIOR_MENU = "╚" + "═" * (LARGURA_MENU_LATERAL - 2) + "╝"
SEPARADOR_MENU = "╠" + "═" * (LARGURA_MENU_LATERAL - 2) + "╣"        # linha que divide uma seção da outra

def linha_menu(texto=""):       # monta UMA linha do menu: "║" + texto centralizado + "║" (sem texto = linha vazia)
    return "║" + texto.center(LARGURA_MENU_LATERAL - 2) + "║"

def desenhar_menu_lateral(secoes, x=X_MENU_LATERAL, y=Y_MENU_LATERAL):
    """secoes = lista de seções, e cada seção é uma lista de linhas.
    Uma linha pode ser só o texto ("Dinheiro") ou (texto, cor) pra ter cor (ex: ("$4", W.YELLOW))."""
    altura = tamanho_tela()[1] - y - 1     # linhas livres do y até a borda de baixo da tela

    # passo 1: contar o mínimo de linhas que o menu precisa (sem nenhum espaço extra)
    linhas_de_texto = sum(len(secao) for secao in secoes)   # soma o tamanho de todas as seções
    separadores = len(secoes) - 1                           # tem um separador entre cada seção (então 1 a menos que as seções)
    bordas = 2                                              # a de cima e a de baixo
    minimo = linhas_de_texto + separadores + bordas

    # passo 2: ver quantas linhas sobram no terminal e dividir entre as seções (o menu estica conforme o terminal)
    sobra = max(0, altura - minimo)     # max() pra nao ficar negativo se o terminal for pequeno
    por_secao, resto = divmod(sobra, len(secoes))   # exemplo: sobra 12 e 5 seções -> 2 pra cada seção e 2 que sobram
                                                    # (essas 2 viram 1 linha extra para as 2 primeiras seções)

    # passo 3: montar o menu de cima pra baixo numa lista de (texto, cor)
    linhas = [(BORDA_SUPERIOR_MENU, W.LIGHTGRAY)]
    for i, secao in enumerate(secoes):
        vazias = por_secao + (1 if i < resto else 0)    # linhas vazias dessa seção (+1 se ela está entre as primeiras que pegam o resto)
        acima = vazias // 2                             # metade fica em cima do texto e a outra metade embaixo,
        abaixo = vazias - acima                         # assim o texto fica centralizado na seção
        linhas += [(linha_menu(), W.LIGHTGRAY)] * acima
        for item in secao:
            texto, cor_texto = item if isinstance(item, tuple) else (item, W.WHITE)
            linhas.append((linha_menu(texto), cor_texto))
        linhas += [(linha_menu(), W.LIGHTGRAY)] * abaixo
        if i < len(secoes) - 1:                         # o separador só vai entre seções (nao depois da última)
            linhas.append((SEPARADOR_MENU, W.LIGHTGRAY))
    linhas.append((BORDA_INFERIOR_MENU, W.LIGHTGRAY))

    # passo 4: desenhar de fato, cada linha uma posição abaixo da anterior (a borda ║ fica cinza e o texto colorido)
    for i, (linha, cor_texto) in enumerate(linhas):
        if linha.startswith("║"):
            escrever_em(x, y + i, "║")
            escrever_em(x + 1, y + i, linha[1:-1], cor_texto)
            escrever_em(x + len(linha) - 1, y + i, "║")
        else:
            escrever_em(x, y + i, linha)

# -----------------------------------------------------------------------------------------------------------------------------#


def secoes_do_jogo(estado, titulo=None, nome_mao=""):
    """Monta as seções padrão do menu lateral a partir do estado.
    titulo = linhas da primeira seção (se None, mostra o blind atual). nome_mao = mão que está sendo montada/jogada."""
    blind = estado.blind()
    if titulo is None:
        titulo = [
            (f"{blind['nome']} ({estado.blind_atual + 1}/{len(BLINDS)})", blind["cor"]),
            f"Meta: {blind['meta']} pontos",
            (f"Recompensa: {'$' * blind['recompensa']}", W.YELLOW),
        ]
    metade = (LARGURA_MENU_LATERAL - 2) // 2
    return [
        titulo,
        ["Pontuação da Rodada", (str(estado.pontos), W.LIGHTCYAN)],
        [(nome_mao, W.WHITE), "Fichas   x   Mult", (f"{estado.fichas}   x   {estado.mult}", W.LIGHTCYAN)],
        ["Mãos".center(metade) + "Descartes".center(metade),
         (str(estado.maos).center(metade) + str(estado.descartes).center(metade), W.LIGHTCYAN)],
        ["Dinheiro", (f"${estado.dinheiro}", W.YELLOW)],
    ]
