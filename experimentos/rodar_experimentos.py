import random
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from jogo_velha.heuristica import HeuristicaLinhasAbertas
from jogo_velha.jogadores import JogadorAlfaBeta, JogadorAleatorio, JogadorMinimax, JogadorMinimaxLimitado
from jogo_velha.jogo import JogoDaVelha
from jogo_velha.partida import Partida
from jogo_velha.tabuleiro import O, Tabuleiro, X

PASTA_RESULTADOS = Path(__file__).parent / "resultados"
ESTADOS = ["         ", "X        ", "    X    ", "X   O    ", "XO  X    ", "X O  X   ", "XOX O    "]

jogo = JogoDaVelha()


def limitado(profundidade):
    return lambda simbolo: JogadorMinimaxLimitado(simbolo, profundidade, HeuristicaLinhasAbertas())


IAS = {
    "Minimax": JogadorMinimax,
    "Alfa-Beta": JogadorAlfaBeta,
    "Limitado p=1": limitado(1),
    "Limitado p=2": limitado(2),
    "Limitado p=3": limitado(3),
}


def salvar(nome_arquivo, linhas):
    texto = "\n".join(linhas) + "\n"
    print(texto)
    (PASTA_RESULTADOS / nome_arquivo).write_text(texto)


def casas_jogadas(historico):
    return " ".join(str(casa + 1) for casa in historico)


def medir(classe, estado):
    ia = classe(jogo.jogador_da_vez(estado))
    inicio = time.perf_counter()
    jogada = ia.escolher_jogada(jogo, estado)
    return jogada, ia.contador.nos_expandidos, time.perf_counter() - inicio


def comparar_minimax_e_alfa_beta():
    linhas = ["Estado     Jogada  Nós Minimax  Nós Alfa-Beta  Redução  Tempo Minimax  Tempo Alfa-Beta"]
    for casas in ESTADOS:
        estado = Tabuleiro(casas)
        jogada_mm, nos_mm, tempo_mm = medir(JogadorMinimax, estado)
        jogada_ab, nos_ab, tempo_ab = medir(JogadorAlfaBeta, estado)
        jogada = jogada_mm + 1 if jogada_mm == jogada_ab else "diferente"
        reducao = 100 * (1 - nos_ab / nos_mm)
        linhas.append(f"{casas.replace(' ', '.')}  {jogada:>6}  {nos_mm:>11}  {nos_ab:>13}  {reducao:>6.1f}%"
                      f"  {tempo_mm:>12.3f}s  {tempo_ab:>14.3f}s")
    salvar("a_minimax_x_alfa_beta.txt", linhas)


def jogar_contra_aleatorio(criar_ia, ia_joga_de_x):
    ia = criar_ia(X if ia_joga_de_x else O)
    aleatorio = JogadorAleatorio(O if ia_joga_de_x else X)
    partida = Partida(jogo, ia, aleatorio) if ia_joga_de_x else Partida(jogo, aleatorio, ia)
    vencedor = partida.jogar()
    if vencedor is None:
        return "empate", partida.historico
    return ("vitória" if vencedor == ia.simbolo else "derrota"), partida.historico


def contra_aleatorio():
    random.seed(2026)
    linhas = ["IA            Vitórias  Empates  Derrotas  (200 partidas: 100 de X e 100 de O)"]
    exemplos = []
    for nome, criar_ia in IAS.items():
        contagem = {"vitória": 0, "empate": 0, "derrota": 0}
        for numero in range(200):
            resultado, historico = jogar_contra_aleatorio(criar_ia, numero % 2 == 0)
            contagem[resultado] += 1
            if resultado == "derrota" and contagem["derrota"] == 1:
                simbolo = "X" if numero % 2 == 0 else "O"
                exemplos.append(f"{nome} ({simbolo}) perdeu. Casas jogadas: {casas_jogadas(historico)}")
        linhas.append(f"{nome:<12}  {contagem['vitória']:>8}  {contagem['empate']:>7}  {contagem['derrota']:>8}")
    salvar("b_contra_aleatorio.txt", linhas + ["", "Primeira derrota de cada IA:"] + exemplos)


def limitado_contra_alfa_beta():
    linhas = ["Profundidade  Limitado de X  Limitado de O  (resultado para o limitado)"]
    derrotas = []
    for profundidade in range(1, 6):
        resultados = []
        for limitado_de_x in (True, False):
            ia = limitado(profundidade)(X if limitado_de_x else O)
            alfa_beta = JogadorAlfaBeta(O if limitado_de_x else X)
            partida = Partida(jogo, ia, alfa_beta) if limitado_de_x else Partida(jogo, alfa_beta, ia)
            vencedor = partida.jogar()
            resultado = "empate" if vencedor is None else "vitória" if vencedor == ia.simbolo else "derrota"
            resultados.append(resultado)
            if resultado == "derrota":
                derrotas.append(f"p={profundidade} de {ia.simbolo}: casas jogadas {casas_jogadas(partida.historico)}")
        linhas.append(f"{profundidade:>12}  {resultados[0]:>13}  {resultados[1]:>13}")
    salvar("c_limitado_x_alfa_beta.txt", linhas + ["", "Derrotas:"] + derrotas)


if __name__ == "__main__":
    comparar_minimax_e_alfa_beta()
    contra_aleatorio()
    limitado_contra_alfa_beta()
