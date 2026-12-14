from abc import ABC, abstractmethod

from jogo_velha.tabuleiro import LINHAS_VENCEDORAS, O, Tabuleiro, X


class Heuristica(ABC):
    @abstractmethod
    def avaliar(self, estado: Tabuleiro, jogador: str) -> float: ...


class HeuristicaLinhasAbertas(Heuristica):
    def avaliar(self, estado: Tabuleiro, jogador: str) -> float:
        adversario = O if jogador == X else X
        abertas_jogador = self._linhas_sem(estado, adversario)
        abertas_adversario = self._linhas_sem(estado, jogador)
        return (abertas_jogador - abertas_adversario) / 9

    def _linhas_sem(self, estado: Tabuleiro, simbolo: str) -> int:
        casas = estado.casas
        total = 0
        for a, b, c in LINHAS_VENCEDORAS:
            if simbolo not in (casas[a], casas[b], casas[c]):
                total += 1
        return total
