import WConio2 as W

from configs.rules.blind import BLINDS
from assets.art.base import limpar_tela, borda, ler_tecla, tamanho_tela, esperar_tela_caber, caixa
from assets.art.menu import menu_pausa
from assets.art.menu_lateral import desenhar_menu_lateral, secoes_do_jogo
from src.screens.tela import area_direita, fim_dos_coringas, desenhar_coringas, ajuda

# tela de escolher o próximo blind: mostra os 3 desafios da rodada e qual é o próximo

LARGURA_BLIND = 25
ALTURA_BLIND = 13


def desenhar_selecao(estado):
    esperar_tela_caber()
    limpar_tela()
    borda()
    desenhar_menu_lateral(secoes_do_jogo(estado, titulo=["Escolha seu", "próximo Blind"]))
    desenhar_coringas(estado)
    ajuda("[Enter] Jogar o blind  [ESC] Pausa")

    x, largura = area_direita()
    espaco = (largura - len(BLINDS) * LARGURA_BLIND) // (len(BLINDS) + 1)
    _, altura = tamanho_tela()
    y = fim_dos_coringas() + max(1, (altura - 2 - fim_dos_coringas() - ALTURA_BLIND) // 2)

    for i, blind in enumerate(BLINDS):
        linhas = [blind["nome"], "", "Meta", f"{blind['meta']} pontos", "", "Recompensa", "$" * blind["recompensa"], ""]
        if i < estado.blind_atual:                          # já venceu
            texto_cor, topo, base = W.DARKGRAY, "VENCIDO", None
            linhas.append("Derrotado")
        elif i == estado.blind_atual:                       # é o próximo
            texto_cor, topo, base = blind["cor"], "PRÓXIMO", "[Enter] Jogar"
            linhas.append("")
        else:                                               # ainda vai chegar
            texto_cor, topo, base = W.LIGHTGRAY, None, None
            linhas.append("Em breve")
        xb = x + espaco + i * (LARGURA_BLIND + espaco)
        caixa(xb, y, LARGURA_BLIND, ALTURA_BLIND, linhas, texto_cor, topo=topo, base=base)


def tela_selecao(estado):
    """Espera o jogador começar o próximo blind. Devolve "jogar" ou "sair"."""
    tamanho = None
    while True:
        if tamanho != tamanho_tela():
            desenhar_selecao(estado)
            tamanho = tamanho_tela()
        tecla = ler_tecla()
        if tecla == "enter":
            return "jogar"
        if tecla == "esc":
            if menu_pausa() == 1:
                return "sair"
            tamanho = None
