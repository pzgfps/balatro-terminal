import os

# todas as constantes do jogo ficam aqui: pra mudar uma regra ou um tamanho, é só mudar o número

# --- tamanho mínimo do terminal ---
# o terminal do Windows abre com 120 x 30, então é preciso aumentar ou maximizar a janela.
# As 8 cartas da mão definem a largura; coringas + mesa + mão definem a altura
MIN_COLUNAS = 150
MIN_LINHAS = 37

# --- menu lateral (menu_lateral.py) ---
LARGURA_MENU_LATERAL = 30    # largura do menu lateral (contando as duas bordas)
X_MENU_LATERAL = 6           # coluna onde o menu lateral começa (deixa um espaço entre ele e a borda da tela)
Y_MENU_LATERAL = 1           # linha onde o menu lateral começa

# --- menus (menu.py) ---
OPCOES_MENU = ["Continuar", "Novo Jogo", "Configurações"]   # opções do menu inicial
OPCOES_CONFIG = ["Voltar", "Sair"]                          # opções do menu de configurações
OPCOES_PAUSA = ["Voltar ao jogo", "Salvar e sair"]          # opções do menu de pausa (tecla ESC)
LARGURA_BOTAO = 25          # largura de cada botão do menu
ESPACO = 5                  # espaço entre um botão e outro

# --- cartas ---
VALORES = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]   # em ordem de força (a posição na lista é usada pra ordenar e achar sequências)
NAIPES = ["ouros", "espadas", "copas", "paus"]

# --- partida ---
TAMANHO_MAO = 8             # cartas na mão do jogador
MAX_JOGADAS = 5             # máximo de cartas por jogada
MAOS_INICIAIS = 4
DESCARTES_INICIAIS = 3
DINHEIRO_INICIAL = 4
MAX_CORINGAS = 5            # quantos coringas o jogador pode ter ao mesmo tempo

# --- dinheiro ganho ao vencer um blind ---
DINHEIRO_POR_MAO = 1        # $1 para cada mão que sobrou
JUROS_A_CADA = 5            # $1 de juros para cada $5 que o jogador tem...
JUROS_MAXIMO = 5            # ...mas no máximo $5 de juros

# --- loja ---
ITENS_NA_LOJA = 2           # quantos itens aparecem à venda
REROLL_INICIAL = 5          # preço do primeiro reroll (cada reroll na mesma loja fica $1 mais caro)
PRECO_PLANETA = 3
PESO_CORINGA = 20           # chance de cada item ser coringa ou planeta (20 em 24 coringa, 4 em 24 planeta)
PESO_PLANETA = 4

# --- tamanho do desenho da carta (os moldes ficam em configs/rules/carta.py) ---
LARGURA_CARTA = 11
ALTURA_CARTA = 8

# --- animação da pontuação (em segundos) ---
PAUSA_PASSO = 0.35          # tempo entre cada carta/coringa que pontua
PAUSA_FINAL = 0.9           # tempo mostrando o total da jogada

# --- arquivo onde a partida é salva (fica na pasta principal do projeto) ---
PASTA_PROJETO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ARQUIVO_SAVE = os.path.join(PASTA_PROJETO, "save.json")

# --- teclas (códigos que o WConio2.getch() devolve) ---
SETA_ESQUERDA = 75
SETA_DIREITA = 77
SETA_CIMA = 72
SETA_BAIXO = 80
ENTER = 13
ESC = 27
PREFIXOS_ESPECIAIS = (0, 224)   # setas e teclas F mandam DOIS códigos: primeiro 0 ou 224, depois o da tecla
