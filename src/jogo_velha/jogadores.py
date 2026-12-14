import math
import random
from abc import ABC, abstractmethod

from jogo_velha.contador import ContadorNos
from jogo_velha.heuristica import Heuristica
from jogo_velha.jogo import Jogo
from jogo_velha.tabuleiro import Tabuleiro


class Jogador(ABC):
    nome = ""

    def __init__(self, simbolo: str) -> None:
        self.simbolo = simbolo

    @abstractmethod
    def escolher_jogada(self, jogo: Jogo, estado: Tabuleiro) -> int: ...


class JogadorHumano(Jogador):
    nome = "Humano"

    def escolher_jogada(self, jogo: Jogo, estado: Tabuleiro) -> int:
        while True:
            texto = input(f"Sua jogada ({self.simbolo}), casa de 1 a 9: ")
            if texto.isdecimal() and int(texto) - 1 in jogo.acoes(estado):
                return int(texto) - 1
            print("Jogada inválida.")


class JogadorAleatorio(Jogador):
    nome = "Aleatório"

    def escolher_jogada(self, jogo: Jogo, estado: Tabuleiro) -> int:
        return random.choice(jogo.acoes(estado))


class JogadorMinimax(Jogador):
    nome = "Minimax"

    def __init__(self, simbolo: str) -> None:
        super().__init__(simbolo)
        self.contador = ContadorNos()

    def escolher_jogada(self, jogo: Jogo, estado: Tabuleiro) -> int:
        melhor_acao, melhor_valor = None, -math.inf
        for acao in jogo.acoes(estado):
            valor = self._minimax(jogo, jogo.resultado(estado, acao), 1)
            if valor > melhor_valor:
                melhor_acao, melhor_valor = acao, valor
        return melhor_acao

    def _minimax(self, jogo: Jogo, estado: Tabuleiro, profundidade: int) -> float:
        self.contador.incrementar()
        if self._parar(jogo, estado, profundidade):
            return self._avaliar(jogo, estado, profundidade)
        valores = [self._minimax(jogo, jogo.resultado(estado, acao), profundidade + 1)
                   for acao in jogo.acoes(estado)]
        return max(valores) if jogo.jogador_da_vez(estado) == self.simbolo else min(valores)

    def _parar(self, jogo: Jogo, estado: Tabuleiro, profundidade: int) -> bool:
        return jogo.terminal(estado)

    def _avaliar(self, jogo: Jogo, estado: Tabuleiro, profundidade: int) -> float:
        return jogo.utilidade(estado, self.simbolo) / profundidade


class JogadorAlfaBeta(JogadorMinimax):
    nome = "Alfa-Beta"

    def escolher_jogada(self, jogo: Jogo, estado: Tabuleiro) -> int:
        melhor_acao, alfa = None, -math.inf
        for acao in jogo.acoes(estado):
            valor = self._alfa_beta(jogo, jogo.resultado(estado, acao), alfa, math.inf, 1)
            if valor > alfa:
                melhor_acao, alfa = acao, valor
        return melhor_acao

    def _alfa_beta(self, jogo: Jogo, estado: Tabuleiro, alfa: float, beta: float,
                   profundidade: int) -> float:
        self.contador.incrementar()
        if self._parar(jogo, estado, profundidade):
            return self._avaliar(jogo, estado, profundidade)
        if jogo.jogador_da_vez(estado) == self.simbolo:
            valor = -math.inf
            for acao in jogo.acoes(estado):
                valor = max(valor, self._alfa_beta(jogo, jogo.resultado(estado, acao),
                                                   alfa, beta, profundidade + 1))
                if valor >= beta:
                    return valor
                alfa = max(alfa, valor)
            return valor
        valor = math.inf
        for acao in jogo.acoes(estado):
            valor = min(valor, self._alfa_beta(jogo, jogo.resultado(estado, acao),
                                               alfa, beta, profundidade + 1))
            if valor <= alfa:
                return valor
            beta = min(beta, valor)
        return valor


class JogadorMinimaxLimitado(JogadorAlfaBeta):
    nome = "Minimax limitado"

    def __init__(self, simbolo: str, profundidade_max: int, heuristica: Heuristica) -> None:
        super().__init__(simbolo)
        self._profundidade_max = profundidade_max
        self._heuristica = heuristica

    def _parar(self, jogo: Jogo, estado: Tabuleiro, profundidade: int) -> bool:
        return jogo.terminal(estado) or profundidade == self._profundidade_max

    def _avaliar(self, jogo: Jogo, estado: Tabuleiro, profundidade: int) -> float:
        if jogo.terminal(estado):
            return super()._avaliar(jogo, estado, profundidade)
        return self._heuristica.avaliar(estado, self.simbolo) / profundidade
