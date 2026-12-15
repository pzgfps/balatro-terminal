import WConio2 as W

from configs.rules.blind import BLINDS, calcular_recompensa
from assets.art.base import limpar_tela, borda, ler_tecla, esperar_tela_caber, caixa, tamanho_tela
from assets.art.menu_lateral import desenhar_menu_lateral, secoes_do_jogo
from src.screens.tela import area_direita, fim_dos_coringas, desenhar_coringas, ajuda

# telas que aparecem quando um blind acaba: recompensa (venceu o blind), vitória (venceu os 3) e derrota

LARGURA_QUADRO = 52


def linha_pontilhada(texto, valor, largura):    # "Blind derrotado ............ $3"
    direita = f" ${valor}"
    return texto + " " + "." * (largura - len(texto) - len(direita) - 1) + direita


def quadro(estado, linhas, texto_cor, topo, base):     # desenha a tela com o menu lateral e um quadro no meio da área da direita
    esperar_tela_caber()
    limpar_tela()
    borda()
    desenhar_menu_lateral(secoes_do_jogo(estado))
    desenhar_coringas(estado)
    ajuda("[Enter] Continuar")
    x, largura = area_direita()
    _, altura = tamanho_tela()
    h = len(linhas) + 4
    y = fim_dos_coringas() + max(1, (altura - 2 - fim_dos_coringas() - h) // 2)
    caixa(x + (largura - LARGURA_QUADRO) // 2, y, LARGURA_QUADRO, h, linhas, texto_cor, topo=topo, base=base)
    while ler_tecla() != "enter":
        pass


def tela_recompensa(estado):
    """Depois de vencer um blind: alguns coringas podem sumir, e o jogador recebe o dinheiro."""
    sumiram = [coringa for coringa in estado.coringas if coringa.fim_do_blind(estado)]
    for coringa in sumiram:
        estado.coringas.remove(coringa)

    blind = estado.blind()
    ganhos = calcular_recompensa(blind, estado.maos, estado.dinheiro)
    total = sum(valor for _, valor in ganhos)
    interno = LARGURA_QUADRO - 6

    linhas = [f"{blind['nome']} derrotado!", "", f"Pontos: {estado.pontos} / {blind['meta']}", ""]
    linhas += [linha_pontilhada(texto, valor, interno) for texto, valor in ganhos]
    linhas += ["", linha_pontilhada("Total", total, interno)]
    for coringa in sumiram:
        linhas += ["", f"{coringa.nome} estragou e sumiu!"]

    quadro(estado, linhas, blind["cor"], "RECOMPENSA", f"[Enter] Receber ${total}")
    estado.dinheiro += total


def tela_vitoria(estado):
    linhas = ["VOCÊ VENCEU!", "", f"Derrotou os {len(BLINDS)} blinds da rodada.", "",
              f"Pontos no último blind: {estado.pontos}", f"Dinheiro final: ${estado.dinheiro}",
              f"Coringas: {len(estado.coringas)}"]
    quadro(estado, linhas, W.LIGHTGREEN, "FIM DA RODADA", "[Enter] Voltar ao menu")


def tela_derrota(estado):
    blind = estado.blind()
    linhas = ["FIM DE JOGO", "", f"Suas mãos acabaram no {blind['nome']}.", "",
              f"Pontos: {estado.pontos} / {blind['meta']}",
              f"Faltaram {blind['meta'] - estado.pontos} pontos."]
    quadro(estado, linhas, W.LIGHTRED, "DERROTA", "[Enter] Voltar ao menu")
