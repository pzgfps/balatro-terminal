import time

import WConio2 as W

from configs.config import PAUSA_PASSO, PAUSA_FINAL, LARGURA_CARTA, ALTURA_CARTA, MAX_JOGADAS
from configs.mao import alternar_selecao, tirar_da_mao
from configs.pontuacao import calcular_pontuacao
from configs.rules.tipo_de_mao import identificar_mao, fichas_e_mult, mao_do_nivel
from assets.art.base import (escrever_em, limpar_tela, limpar_area, borda, ler_tecla, limpar_teclado,
                             tamanho_tela, esperar_tela_caber)
from assets.art.menu import menu_pausa
from assets.art.menu_lateral import desenhar_menu_lateral, secoes_do_jogo
from src.screens.tela import (area_direita, fim_dos_coringas, mensagem, ajuda, desenhar_coringas, desenhar_carta,
                              posicoes_cartas, posicoes_mao, ELEVACAO, MARGEM_MAO)

# tela do blind: o jogador marca cartas (1 a 8), joga (J) ou descarta (D) até bater a meta ou acabar as mãos

AJUDA = "[1-8] Marcar  [J] Jogar  [D] Descartar  [ESC] Pausa"


def calcular_layout():
    """Linhas (y) de cada parte da tela, calculadas a partir do tamanho do terminal (de baixo pra cima).
    De cima pra baixo: coringas | mensagem, passo, "+11" e mesa (cartas jogadas) | mão | números | ajuda"""
    _, altura = tamanho_tela()
    y_ajuda = altura - 2
    livre_inicio = fim_dos_coringas()
    precisa = (3 + ALTURA_CARTA) + ELEVACAO + ALTURA_CARTA + 1      # mesa + carta marcada subindo + mão + números
    sobra = max(0, (y_ajuda - livre_inicio) - precisa)              # linhas livres que sobram no terminal
    margem = min(MARGEM_MAO, sobra // 3)        # parte da sobra levanta a mão, pra ela não ficar colada embaixo
    sobra -= margem
    y_numeros = y_ajuda - 1 - margem            # [1] [2] ... embaixo das cartas
    y_cartas = y_numeros - ALTURA_CARTA         # cartas da mão
    y_mao_nome = livre_inicio + sobra // 2      # nome da mão marcada / mensagens (no meio do espaço que sobrou)
    return {
        "mensagem": y_mao_nome,
        "passo": y_mao_nome + 1,                # o que está pontuando agora (ex: "Coringa: +4 Mult")
        "mais": y_mao_nome + 2,                 # "+11" em cima da carta que pontuou
        "mesa": y_mao_nome + 3,                 # cartas jogadas
        "cartas": y_cartas,
        "numeros": y_numeros,
    }


def preparar_preview(estado, selecionadas):
    """Coloca no estado as fichas x mult da mão marcada (como no jogo original, aparece antes de jogar).
    Devolve o nome da mão pra mostrar no menu lateral."""
    if not selecionadas:
        estado.fichas, estado.mult = 0, 0
        return ""
    nome = identificar_mao(selecionadas)
    nivel = estado.niveis[mao_do_nivel(nome)]
    estado.fichas, estado.mult = fichas_e_mult(nome, nivel)
    return f"{nome} (nv. {nivel})"


def desenhar_mao(estado, selecionadas, layout):
    x, largura = area_direita()
    limpar_area(x, layout["cartas"] - ELEVACAO, largura, ALTURA_CARTA + ELEVACAO + 1)
    xs = posicoes_mao()
    for i, carta in enumerate(estado.mao):
        marcada = carta in selecionadas
        y = layout["cartas"] - ELEVACAO if marcada else layout["cartas"]     # carta marcada sobe
        desenhar_carta(carta, xs[i], y)
        escrever_em(xs[i], layout["numeros"], f"[{i + 1}]".center(LARGURA_CARTA), W.YELLOW if marcada else W.DARKGRAY)


def desenhar_tudo(estado, selecionadas, layout):
    esperar_tela_caber()
    limpar_tela()
    borda()
    desenhar_coringas(estado)
    ajuda(AJUDA)
    desenhar_mao(estado, selecionadas, layout)


# ------------------------------------------------------- Jogar -------------------------------------------------------#

def animar_jogada(estado, cartas, jogada, layout):
    """Mostra a pontuação passo a passo: cada carta que pontua e cada coringa que ativa."""
    xs = posicoes_cartas(len(cartas))
    for carta, x in zip(cartas, xs):                # cartas que não pontuam ficam apagadas
        desenhar_carta(carta, x, layout["mesa"], apagada=carta not in jogada.pontuam)

    nome = f"{jogada.nome} (nv. {jogada.nivel})"
    x_area, largura = area_direita()
    for passo in jogada.passos:
        estado.fichas, estado.mult = passo.fichas, passo.mult
        desenhar_menu_lateral(secoes_do_jogo(estado, nome_mao=nome))
        cor_passo = W.LIGHTBLUE if "Fichas" in passo.texto else W.LIGHTRED
        mensagem(layout["passo"], passo.texto, cor_passo)
        limpar_area(x_area, layout["mais"], largura, 1)
        if passo.carta is not None:                 # escreve o "+11" em cima da carta que pontuou
            valor = passo.texto.split(": ")[-1].split(" ")[0]
            escrever_em(xs[cartas.index(passo.carta)], layout["mais"], valor.center(LARGURA_CARTA), cor_passo)
        if passo.coringa is not None:               # acende o coringa que ativou
            desenhar_coringas(estado, destaque=passo.coringa)
        time.sleep(PAUSA_PASSO)
        if passo.coringa is not None:
            desenhar_coringas(estado)

    limpar_area(x_area, layout["mais"], largura, 1)
    mensagem(layout["passo"], f"{jogada.fichas} x {jogada.mult} = {jogada.total()} pontos!", W.YELLOW)
    time.sleep(PAUSA_FINAL)


def jogar(estado, selecionadas, layout):
    cartas = tirar_da_mao(estado.mao, selecionadas)     # na ordem em que estavam na mão (é a ordem que pontua)
    estado.maos -= 1
    jogada = calcular_pontuacao(cartas, estado)

    desenhar_mao(estado, [], layout)                    # a mão fica sem as cartas jogadas
    animar_jogada(estado, cartas, jogada, layout)

    estado.pontos += jogada.total()
    estado.fichas, estado.mult = 0, 0
    x, largura = area_direita()
    limpar_area(x, layout["passo"], largura, 2 + ALTURA_CARTA)     # limpa a mesa
    estado.comprar()
    limpar_teclado()


# ---------------------------------------------------- Loop do blind ----------------------------------------------------#

def jogar_blind(estado):
    """Roda o blind até o jogador vencer, perder ou sair. Devolve "venceu", "perdeu" ou "sair"."""
    if estado.pontos >= estado.blind()["meta"]:     # (só acontece se o jogo fechou bem na hora de vencer/perder)
        return "venceu"
    if estado.maos == 0:
        return "perdeu"

    selecionadas = []
    aviso = ""
    tamanho = None
    while True:
        if tamanho != tamanho_tela():               # primeira vez (ou a janela mudou de tamanho): desenha tudo
            layout = calcular_layout()
            desenhar_tudo(estado, selecionadas, layout)
            tamanho = tamanho_tela()

        nome_mao = preparar_preview(estado, selecionadas)
        desenhar_menu_lateral(secoes_do_jogo(estado, nome_mao=nome_mao))
        mensagem(layout["mensagem"], aviso, W.YELLOW)

        tecla = ler_tecla()
        aviso = ""

        if len(tecla) == 1 and tecla in "12345678":         # marcar/desmarcar carta
            i = int(tecla) - 1
            if i < len(estado.mao):
                aviso = alternar_selecao(estado.mao[i], selecionadas)
                desenhar_mao(estado, selecionadas, layout)

        elif tecla == "j":                                  # jogar
            if not selecionadas:
                aviso = f"Marque de 1 a {MAX_JOGADAS} cartas para jogar."
            else:
                jogar(estado, selecionadas, layout)
                selecionadas = []
                if estado.pontos >= estado.blind()["meta"]:
                    return "venceu"
                if estado.maos == 0:
                    return "perdeu"
                desenhar_mao(estado, selecionadas, layout)
                desenhar_coringas(estado)                   # atualiza o contador do baralho

        elif tecla == "d":                                  # descartar
            if estado.descartes == 0:
                aviso = "Você não tem mais descartes."
            elif not selecionadas:
                aviso = f"Marque de 1 a {MAX_JOGADAS} cartas para descartar."
            else:
                tirar_da_mao(estado.mao, selecionadas)
                estado.descartes -= 1
                selecionadas = []
                estado.comprar()
                desenhar_mao(estado, selecionadas, layout)
                desenhar_coringas(estado)

        elif tecla == "esc":
            if menu_pausa() == 1:
                return "sair"
            tamanho = None
