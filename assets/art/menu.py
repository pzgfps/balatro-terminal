import WConio2 as W
from configs.config import OPCOES_CONFIG, OPCOES_MENU, OPCOES_PAUSA, LARGURA_BOTAO, ESPACO
from assets.art.logo import LOGO_BALATRO, desenhar_logo
from assets.art.base import borda, escrever_em, limpar_tela, ler_tecla, tamanho_tela, esperar_tela_caber, caixa

# ----------------------------------------------------Desenhar as Opções-------------------------------------------------------------#

def desenhar_opcoes(OPCOES, selecionada, desativadas=()):   # funcao para desenhar as opcoes (para alterar as opcoes basta alterar o parametro OPCOES)
    total = len(OPCOES) * LARGURA_BOTAO + (len(OPCOES) - 1) * ESPACO
    x = (tamanho_tela()[0] - total) // 2              # centraliza o conjunto de botões
    y = 3 + len(LOGO_BALATRO) + 2                     # linha das opções (fixa)

    for i, texto in enumerate(OPCOES):
        x_opcao = x + i * (LARGURA_BOTAO + ESPACO)    # y fixo, só o x muda
        cor_texto = W.DARKGRAY if i in desativadas else W.LIGHTGRAY   # opção desativada fica cinza escuro
        if i == selecionada:                          # se o 'i' for selecionada ele vai deixar com o fundo cinza e o texto preto
            escrever_em(x_opcao, y, texto.center(LARGURA_BOTAO), W.BLACK, W.LIGHTGRAY)
        else:                                         # as outras opções ficam com o fundo preto e o texto cinza
            escrever_em(x_opcao, y, texto.center(LARGURA_BOTAO), cor_texto)

def desenhar_aviso(texto):          # mensagem embaixo das opções (ex: "Nenhum jogo salvo")
    largura = tamanho_tela()[0]
    y = 3 + len(LOGO_BALATRO) + 4
    escrever_em(1, y, texto.center(largura - 2), W.YELLOW)

# ------------------------------------------------------------------------------------------------------------------------------------#

# ----------------------------------------------------Desenhar os Menus---------------------------------------------------------------#

def escolher_opcao(OPCOES, desativadas=(), aviso=""):
    """Desenha a tela com logo e opções e espera o jogador escolher. Devolve o número da opção escolhida.
    (o menu inicial e o de configurações são iguais, só mudam as opções, por isso usam a mesma função)"""
    esperar_tela_caber()                # se o terminal for pequeno, pede pra aumentar antes de desenhar
    limpar_tela()                       # limpa a tela e tira o cursor
    borda()                             # desenha a borda
    desenhar_logo()                     # desenha a logo
    desenhar_aviso(aviso)
    selecionada = 0                     # cria a variável selecionada que é usada na funcao desenhar_opcoes
    while True:
        desenhar_opcoes(OPCOES, selecionada, desativadas)
        tecla = ler_tecla()                         # pega a tecla (já traduzida pelo ler_tecla do base.py)
        if tecla in ("esquerda", "a"):              # seta pra esquerda ou A
            selecionada = (selecionada - 1) % len(OPCOES)
        elif tecla in ("direita", "d"):             # seta pra direita ou D
            selecionada = (selecionada + 1) % len(OPCOES)
        elif tecla == "enter":
            return selecionada

def menu_inicial(tem_save=True, aviso=""):     # menu principal. Se não tiver save, o "Continuar" fica cinza escuro
    desativadas = () if tem_save else (0,)
    return escolher_opcao(OPCOES_MENU, desativadas, aviso)

def menu_configuracoes():            # funcao para criar o menu de configuracoes
    return escolher_opcao(OPCOES_CONFIG)

def menu_pausa():
    """Caixa no meio da tela com as opções de pausa. Devolve 0 (voltar ao jogo) ou 1 (salvar e sair).
    Quem chama precisa redesenhar a tela depois, porque a caixa fica por cima."""
    largura, altura = tamanho_tela()
    w, h = 34, 9
    x, y = (largura - w) // 2, (altura - h) // 2
    selecionada = 0
    while True:
        caixa(x, y, w, h, [], W.WHITE, topo="PAUSA", base="Enter confirma")
        for i, texto in enumerate(OPCOES_PAUSA):
            if i == selecionada:
                escrever_em(x + 3, y + 3 + i * 2, texto.center(w - 6), W.BLACK, W.LIGHTGRAY)
            else:
                escrever_em(x + 3, y + 3 + i * 2, texto.center(w - 6))
        tecla = ler_tecla()
        if tecla in ("cima", "w"):
            selecionada = (selecionada - 1) % len(OPCOES_PAUSA)
        elif tecla in ("baixo", "s"):
            selecionada = (selecionada + 1) % len(OPCOES_PAUSA)
        elif tecla == "enter":
            return selecionada
        elif tecla == "esc":            # ESC de novo volta pro jogo
            return 0

# ------------------------------------------------------------------------------------------------------------------------------------#
