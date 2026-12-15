# Para jogar, rode SEMPRE a partir da pasta principal do projeto:   python main.py
# (rodar um arquivo de dentro das pastas direto dá erro de import, porque o Python não acha as pastas configs/assets/src)

import WConio2 as W

from assets.art.base import limpar_tela, cor
from assets.art.menu import menu_inicial, menu_configuracoes       # chamando as funcoes do menu
from assets.art.menu_compra import rodar_loja
from configs.estado import Estado                                   # o objeto estado guarda todos os dados da partida
from configs.rules.blind import BLINDS
from configs.rules.loja import nova_loja
from configs.salvamento import salvar, carregar, apagar_save, existe_save
from src.screens.jogando import jogar_blind
from src.screens.resultado import tela_recompensa, tela_vitoria, tela_derrota
from src.screens.selecao import tela_selecao


def partida(estado):
    """Roda a partida a partir da fase em que o estado está (por isso serve tanto pro Novo Jogo quanto pro Continuar).
    Volta pro menu quando o jogador sai pela pausa, vence os 3 blinds ou perde."""
    while True:
        if estado.fase == "selecao":                # escolher o próximo blind
            salvar(estado)
            if tela_selecao(estado) == "sair":
                return
            estado.iniciar_blind()

        elif estado.fase == "jogando":              # jogando o blind
            resultado = jogar_blind(estado)
            if resultado == "sair":
                salvar(estado)                      # salva no meio do blind (mão, baralho, pontos...)
                return
            if resultado == "perdeu":
                apagar_save()
                tela_derrota(estado)
                return
            tela_recompensa(estado)                 # venceu o blind
            if estado.blind_atual == len(BLINDS) - 1:
                apagar_save()
                tela_vitoria(estado)
                return
            estado.ir_para_loja()

        elif estado.fase == "loja":
            if estado.loja is None:
                estado.loja = nova_loja(estado)
            salvar(estado)
            if rodar_loja(estado) == "sair":
                salvar(estado)                      # salva de novo (com o que foi comprado)
                return
            estado.fase = "selecao"
            estado.loja = None


def main():
    aviso = ""
    while True:
        opcao = menu_inicial(existe_save(), aviso)
        aviso = ""
        if opcao == 0:                              # Continuar
            estado = carregar()
            if estado is None:
                aviso = "Nenhum jogo salvo. Comece um Novo Jogo."
            else:
                partida(estado)
        elif opcao == 1:                            # Novo Jogo
            partida(Estado())
        elif opcao == 2:                            # Configurações
            if menu_configuracoes() == 1:
                return


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:                       # Ctrl+C fecha o jogo sem mostrar erro
        pass
    finally:                                        # sempre devolve o terminal ao normal (cor e cursor)
        limpar_tela()
        cor()
        W.setcursortype(1)
        print("Você escolheu fechar o jogo, até mais!")
