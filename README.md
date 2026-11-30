# 🃏 Balatro Terminal

Uma versão do **Balatro** para jogar no terminal: um jogo de cartas que mistura **pôquer** com **coringas** capazes de turbinar a sua pontuação.

> 🚧 Jogo em desenvolvimento: algumas partes ainda não estão disponíveis.

## Como rodar

Requisitos: **Windows**, **Python 3.7+** e **Git**.

```bash
git clone https://github.com/pzgfps/balatro-terminal.git
cd balatro-terminal
pip install WConio2
python main.py
```

Use a janela do terminal grande (maximizada), para as telas caberem.

## Como funciona

Você monta mãos de pôquer com até 5 cartas. Cada mão vale uma quantidade de **fichas** e um **multiplicador**, e a pontuação é um vezes o outro. Quanto mais forte a mão, mais pontos.

## Mãos

Da mais fraca para a mais forte:

1. Carta Alta
2. Par
3. Dois Pares
4. Trinca
5. Sequência
6. Flush
7. Full House
8. Quadra
9. Straight Flush
10. Royal Flush

## Coringas

| Coringa | Efeito |
|---|---|
| **Joker** | Soma 4 ao multiplicador |
| **Erro de impressão** | Soma um valor surpresa, de 0 a 23, ao multiplicador |
| **Cume Místico** | Soma 15 ao multiplicador quando seus descartes acabam |
| **Cavendish** | Triplica o multiplicador |

## Loja

Com o seu dinheiro, a loja oferecerá coringas, planetas, vouchers e pacotes para fortalecer a sua jogada.
