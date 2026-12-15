import msvcrt       # teclado do Windows (o WConio2 também usa ele por baixo)
import shutil
import textwrap

import WConio2 as W

from configs.config import (MIN_COLUNAS, MIN_LINHAS, SETA_ESQUERDA, SETA_DIREITA, SETA_CIMA, SETA_BAIXO,
                            ENTER, ESC, PREFIXOS_ESPECIAIS)

# --------------------------------------------------Funções principais---------------------------------------------------------#
# ATENÇÃO: no WConio2 o gotoxy começa no 0 (a coluna 0 é a primeira da esquerda e a linha 0 é a de cima)

def escrever(texto):                            # o cputs do WConio2 só aceita caracteres de 1 byte e dá erro com acentos (ã, ç)
    print(texto, end="", flush=True)            # e símbolos (♠, █, ═), então usamos o print. end="" = não pula linha,
                                                # flush=True = aparece na hora (senão o texto sai depois, no lugar errado)

def cor(texto_cor=W.LIGHTGRAY, fundo=W.BLACK):  # muda a cor do texto e do fundo de uma vez só
    W.textattr(texto_cor | (fundo << 4))

def escrever_em(x, y, texto, texto_cor=W.LIGHTGRAY, fundo=W.BLACK):    # vai pra (x, y), escreve com a cor e volta a cor normal
    W.gotoxy(x, y)
    cor(texto_cor, fundo)
    escrever(texto)
    cor()

def limpar_tela():
    cor()                   # o clrscr pinta a tela com a cor atual, então volta pra cinza no preto antes
    W.clrscr()
    W.setcursortype(W._NOCURSOR)

def limpar_area(x, y, largura, altura):     # apaga um retângulo da tela escrevendo espaços
    for i in range(altura):
        escrever_em(x, y + i, " " * largura)

def tamanho_tela():
    """Largura e altura que dá pra usar AGORA (lê o terminal na hora).
    O -1 é pra nunca escrever na última coluna/linha: escrever ali faz o terminal rolar a tela."""
    cols, linhas = shutil.get_terminal_size()
    return cols - 1, linhas - 1

def borda():           # essa função serve pra criar as bordas do menu (as linhas horizontas e verticais "delimitantes")
    largura, altura = tamanho_tela()
    cor()
    W.gotoxy(0, 0)
    escrever(largura * "-")             # borda superior
    for linha in range(1, altura - 1):  # a cada iteracao ele adiciona as bordas laterais
        W.gotoxy(0, linha)
        escrever("|" + (largura - 2) * " " + "|")   # escreve a borda esquerda, depois adiciona vários espaços vazios e depois a borda direita
    W.gotoxy(0, altura - 1)
    escrever(largura * "-")             # borda inferior

def esperar_tela_caber():
    """Se o terminal estiver pequeno demais, avisa e espera o jogador aumentar a janela."""
    while True:
        cols, linhas = shutil.get_terminal_size()
        if cols >= MIN_COLUNAS and linhas >= MIN_LINHAS:
            return
        limpar_tela()
        escrever_em(0, 0, f"Aumente a janela do terminal: mínimo {MIN_COLUNAS} x {MIN_LINHAS}, agora está {cols} x {linhas}.")
        escrever_em(0, 1, "Depois aperte qualquer tecla.")
        ler_tecla()

# -----------------------------------------------------------------------------------------------------------------------------#


# -------------------------------------------------------- Teclado -----------------------------------------------------------#

NOMES_SETAS = {SETA_ESQUERDA: "esquerda", SETA_DIREITA: "direita", SETA_CIMA: "cima", SETA_BAIXO: "baixo"}

def ler_tecla():
    """Espera uma tecla e devolve um nome simples: "esquerda", "direita", "cima", "baixo", "enter", "esc",
    ou a própria letra/número em minúsculo (ex: "a", "1")."""
    codigo, letra = W.getch()
    if codigo in PREFIXOS_ESPECIAIS:            # setas mandam dois códigos: primeiro 224 (ou 0) e depois o da seta
        codigo, letra = W.getch()               # por isso lê de novo. Assim o Shift+K (que também é 75) não vira seta
        return NOMES_SETAS.get(codigo, "")
    if codigo == ENTER:
        return "enter"
    if codigo == ESC:
        return "esc"
    return letra.lower()

def limpar_teclado():       # joga fora as teclas apertadas durante uma animação (senão elas "acontecem" depois)
    while msvcrt.kbhit():
        msvcrt.getch()

# -----------------------------------------------------------------------------------------------------------------------------#


# --------------------------------------------------------- Caixas -----------------------------------------------------------#

def quebrar_texto(texto, largura, max_linhas):      # quebra um texto em linhas que cabem na largura (sem cortar palavras)
    return textwrap.wrap(texto, largura)[:max_linhas]

def caixa(x, y, w, h, linhas, texto_cor=W.WHITE, topo=None, base=None, selecionado=False):
    """Desenha uma caixa w x h em (x, y) com as linhas de texto centralizadas.
    topo/base = texto no meio da borda de cima/de baixo (ex: preço "$4" e tecla "[Q]").
    Selecionada = fundo claro."""
    interno = w - 2
    linhas = linhas[:h - 2]                     # se tiver linha demais, corta as que não cabem
    linha_topo = "─" * interno if topo is None else f" {topo} ".center(interno, "─")
    linha_base = "─" * interno if base is None else f" {base} ".center(interno, "─")

    escrever_em(x, y, "┌" + linha_topo + "┐", texto_cor)
    comeco = (h - 2 - len(linhas)) // 2         # linha onde o texto começa (centraliza na vertical)
    for i in range(h - 2):
        k = i - comeco
        texto = linhas[k][:interno] if 0 <= k < len(linhas) else ""
        escrever_em(x, y + 1 + i, "│", texto_cor)
        if selecionado:
            cor(W.BLACK, W.LIGHTGRAY)
        else:
            cor(texto_cor)
        escrever(texto.center(interno))
        cor(texto_cor)
        escrever("│")
    escrever_em(x, y + h - 1, "└" + linha_base + "┘", texto_cor)
    cor()

def moldura(x, y, w, h):
    """Moldura dupla (limpa o interior com espaços)."""
    escrever_em(x, y, "╔" + "═" * (w - 2) + "╗")
    for i in range(1, h - 1):
        escrever_em(x, y + i, "║" + " " * (w - 2) + "║")
    escrever_em(x, y + h - 1, "╚" + "═" * (w - 2) + "╝")

# -----------------------------------------------------------------------------------------------------------------------------#
