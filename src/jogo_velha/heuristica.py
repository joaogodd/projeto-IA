"""Funções de avaliação para a busca com profundidade limitada (EVAL no livro)."""

from abc import ABC, abstractmethod

from jogo_velha.tabuleiro import Tabuleiro


class Heuristica(ABC):
    """Estima o valor de um estado não terminal para um jogador.

    Deve devolver um número estritamente entre -1 e +1, para nunca parecer
    melhor que uma vitória real nem pior que uma derrota real.
    """

    @abstractmethod
    def avaliar(self, estado: Tabuleiro, jogador: str) -> float:
        """Valor estimado do estado do ponto de vista do jogador."""
