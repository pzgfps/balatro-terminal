import json
import os

from configs.config import ARQUIVO_SAVE
from configs.estado import Estado

# o save é um arquivo save.json na pasta do projeto. Ele é gravado ao entrar na loja, antes de cada blind
# e quando o jogador sai pelo menu de pausa (ESC). Quando a partida acaba (vitória ou derrota) ele é apagado.


def existe_save():
    return os.path.exists(ARQUIVO_SAVE)


def salvar(estado):
    with open(ARQUIVO_SAVE, "w", encoding="utf-8") as arquivo:
        json.dump(estado.para_dicionario(), arquivo, ensure_ascii=False, indent=2)


def carregar():     # devolve o Estado salvo, ou None se não tiver save (ou se o arquivo estiver estragado)
    if not existe_save():
        return None
    try:
        with open(ARQUIVO_SAVE, encoding="utf-8") as arquivo:
            return Estado.de_dicionario(json.load(arquivo))
    except (OSError, ValueError, KeyError, TypeError):
        return None


def apagar_save():
    if existe_save():
        os.remove(ARQUIVO_SAVE)
