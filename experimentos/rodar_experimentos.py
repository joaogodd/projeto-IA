import random
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from jogo_velha import JogadorAlfaBeta, JogadorAleatorio, JogadorMinimax, Tabuleiro, jogar_partida

PASTA_RESULTADOS = Path(__file__).parent / "resultados"
ESTADOS = ["         ", "X        ", "    X    ", "X   O    ", "XO  X    ", "X O  X   ", "XOX O    "]


def salvar(nome_arquivo, linhas):
    texto = "\n".join(linhas) + "\n"
    print(texto)
    (PASTA_RESULTADOS / nome_arquivo).write_text(texto)


def medir(classe, casas):
    tabuleiro = Tabuleiro(casas)
    ia = classe("X" if len(tabuleiro.livres()) % 2 == 1 else "O")
    inicio = time.perf_counter()
    jogada = ia.escolher(tabuleiro)
    return jogada, ia.nos, time.perf_counter() - inicio


def comparar_minimax_e_alfa_beta():
    linhas = ["Estado     Jogada  Nós Minimax  Nós Alfa-Beta  Redução  Tempo Minimax  Tempo Alfa-Beta"]
    for casas in ESTADOS:
        jogada_mm, nos_mm, tempo_mm = medir(JogadorMinimax, casas)
        jogada_ab, nos_ab, tempo_ab = medir(JogadorAlfaBeta, casas)
        jogada = jogada_mm + 1 if jogada_mm == jogada_ab else "diferente"
        reducao = 100 * (1 - nos_ab / nos_mm)
        linhas.append(f"{casas.replace(' ', '.')}  {jogada:>6}  {nos_mm:>11}  {nos_ab:>13}  {reducao:>6.1f}%"
                      f"  {tempo_mm:>12.3f}s  {tempo_ab:>14.3f}s")
    salvar("a_minimax_x_alfa_beta.txt", linhas)


def contra_aleatorio():
    random.seed(2026)
    linhas = ["IA            Vitórias  Empates  Derrotas  (200 partidas: 100 de X e 100 de O)"]
    for classe in (JogadorMinimax, JogadorAlfaBeta):
        contagem = {"vitória": 0, "empate": 0, "derrota": 0}
        for numero in range(200):
            if numero % 2 == 0:
                ia = classe("X")
                vencedor = jogar_partida(ia, JogadorAleatorio("O"))
            else:
                ia = classe("O")
                vencedor = jogar_partida(JogadorAleatorio("X"), ia)
            if vencedor is None:
                contagem["empate"] += 1
            elif vencedor == ia.simbolo:
                contagem["vitória"] += 1
            else:
                contagem["derrota"] += 1
        linhas.append(f"{classe.nome:<12}  {contagem['vitória']:>8}  {contagem['empate']:>7}  {contagem['derrota']:>8}")
    salvar("b_contra_aleatorio.txt", linhas)


if __name__ == "__main__":
    comparar_minimax_e_alfa_beta()
    contra_aleatorio()
