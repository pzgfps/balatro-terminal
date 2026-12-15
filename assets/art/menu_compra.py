import WConio2 as W

from configs.config import MAX_CORINGAS
from configs.rules.loja import comprar, vender, reroll, preco_do_item, linhas_do_item
from assets.art.base import (limpar_tela, borda, moldura, caixa, ler_tecla, tamanho_tela, esperar_tela_caber,
                             quebrar_texto, escrever_em)
from assets.art.menu import menu_pausa
from assets.art.menu_lateral import desenhar_menu_lateral, secoes_do_jogo
from src.screens.tela import area_direita, desenhar_coringas, ajuda

# letras que compram os itens à venda (aparecem na borda de baixo de cada caixa).
# Troque as letras como quiser: só não pode repetir nem usar W/S (são dos botões) ou números (vender)
TECLAS_COMPRA = ["q", "e"]      # letra do item 1 e do item 2

ALTURA_PAINEL = 17      # altura da moldura da loja
ALTURA_BOTAO = 5        # altura de cada botão (Próxima Rodada / Reroll)
ALTURA_ITEM = 11        # altura da caixa de cada item
LARGURA_ITEM = 20

# "selecionado" (só os botões são selecionáveis com W/S): 0 = Próxima Rodada, 1 = Reroll
# o resto é escolhido apertando a letra mostrada na borda de baixo da caixa (TECLAS_COMPRA)


def desenhar_loja(estado, selecionado, aviso):
    """Desenha SÓ o painel da loja, encostado embaixo da área da direita."""
    x, largura = area_direita()
    _, altura = tamanho_tela()
    y = altura - 2 - ALTURA_PAINEL              # o painel termina logo acima da linha de ajuda
    moldura(x, y, largura, ALTURA_PAINEL)

    coluna = (largura - 4) // 3                 # o painel tem 3 colunas: botões, item 1 e item 2
    def x_coluna(i, w):                         # x de uma caixa de largura w centralizada na coluna i
        return x + 2 + i * coluna + (coluna - w) // 2

    def cor_de(preco, cor):                     # sem dinheiro suficiente = caixa cinza
        return cor if estado.dinheiro >= preco else W.DARKGRAY

    # coluna 0: botões empilhados
    largura_botao = coluna - 2
    y1 = y + 2
    caixa(x_coluna(0, largura_botao), y1, largura_botao, ALTURA_BOTAO, ["Próxima", "Rodada"],
          W.LIGHTRED, selecionado=(selecionado == 0))
    caixa(x_coluna(0, largura_botao), y1 + ALTURA_ITEM - ALTURA_BOTAO, largura_botao, ALTURA_BOTAO,
          ["Reroll", f"${estado.loja['reroll']}"],
          cor_de(estado.loja["reroll"], W.LIGHTGREEN), selecionado=(selecionado == 1))

    # colunas 1 e 2: itens à venda
    for i, item in enumerate(estado.loja["itens"]):
        xi = x_coluna(1 + i, LARGURA_ITEM)
        if item is None:
            caixa(xi, y1, LARGURA_ITEM, ALTURA_ITEM, ["Comprado"], W.DARKGRAY)
            continue
        nome, tipo, descricao = linhas_do_item(item, estado)
        preco = preco_do_item(item)
        cor_item = W.LIGHTCYAN if item["tipo"] == "planeta" else W.WHITE
        linhas = (quebrar_texto(nome, LARGURA_ITEM - 2, 2) + ["", tipo, ""]
                  + quebrar_texto(descricao, LARGURA_ITEM - 2, 4))
        caixa(xi, y1, LARGURA_ITEM, ALTURA_ITEM, linhas, cor_de(preco, cor_item),
              topo=f"${preco}", base=f"[{TECLAS_COMPRA[i].upper()}] comprar")

    escrever_em(x + 1, y + ALTURA_PAINEL - 3, aviso[:largura - 2].center(largura - 2), W.YELLOW)  # mensagem dentro do painel


def desenhar_partes(estado, selecionado, aviso, vendendo=None):    # o que muda a cada tecla (sem limpar a tela, pra não piscar)
    blind = estado.blind()
    titulo = [("LOJA", W.LIGHTGREEN), f"Próximo: {blind['nome']}", f"Meta: {blind['meta']} pontos"]
    desenhar_menu_lateral(secoes_do_jogo(estado, titulo=titulo))
    desenhar_coringas(estado, venda=True, destaque=vendendo)
    desenhar_loja(estado, selecionado, aviso)


def desenhar_tudo(estado, selecionado, aviso, vendendo=None):
    esperar_tela_caber()
    limpar_tela()
    borda()
    ajuda("[W/S+Enter] Botões  [Q/E] Comprar  [1-5] Vender  [ESC] Pausa")
    desenhar_partes(estado, selecionado, aviso, vendendo)


def rodar_loja(estado):
    """Loop da loja: espera tecla, aplica a ação e redesenha.
    - W ou seta para cima = Próxima Rodada; S ou seta para baixo = Reroll; Enter confirma.
    - Q/E compram os itens; 1 a 5 vendem um coringa (pede confirmação).
    Devolve "proxima" (ir pro próximo blind) ou "sair" (salvar e voltar ao menu)."""
    selecionado = 0
    aviso = ""
    vendendo = None             # coringa esperando a confirmação da venda
    tamanho = None
    while True:
        if tamanho != tamanho_tela():               # primeira vez (ou a janela mudou de tamanho): desenha tudo
            desenhar_tudo(estado, selecionado, aviso, vendendo)
            tamanho = tamanho_tela()
        else:
            desenhar_partes(estado, selecionado, aviso, vendendo)
        tecla = ler_tecla()
        aviso = ""

        if vendendo is not None:                    # a tecla anterior pediu pra vender: Enter confirma, outra cancela
            if tecla == "enter":
                aviso = vender(estado, estado.coringas.index(vendendo))
            else:
                aviso = "Venda cancelada."
            vendendo = None

        elif tecla in ("cima", "w"):
            selecionado = 0
        elif tecla in ("baixo", "s"):
            selecionado = 1
        elif tecla == "enter":
            if selecionado == 0:
                return "proxima"
            aviso = reroll(estado)
        elif tecla in TECLAS_COMPRA:
            aviso = comprar(estado, TECLAS_COMPRA.index(tecla))
        elif len(tecla) == 1 and tecla.isdigit() and 1 <= int(tecla) <= MAX_CORINGAS:
            i = int(tecla) - 1
            if i < len(estado.coringas):
                vendendo = estado.coringas[i]
                aviso = f"Vender {vendendo.nome} por ${vendendo.preco_venda()}?  [Enter] sim  [outra tecla] não"
        elif tecla == "esc":
            if menu_pausa() == 1:
                return "sair"
            tamanho = None
