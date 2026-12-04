"""Funções de avaliação para a busca com profundidade limitada (EVAL no livro)."""

from abc import ABC, abstractmethod

from jogo_velha.tabuleiro import LINHAS_VENCEDORAS, Tabuleiro, adversario


class Heuristica(ABC):
    """Estima o valor de um estado não terminal para um jogador.

    Deve devolver um número estritamente entre -1 e +1, para nunca parecer
    melhor que uma vitória real nem pior que uma derrota real.
    """

    @abstractmethod
    def avaliar(self, estado: Tabuleiro, jogador: str) -> float:
        """Valor estimado do estado do ponto de vista do jogador."""


class HeuristicaLinhasAbertas(Heuristica):
    """Linhas ainda abertas para o jogador menos linhas abertas para o adversário.

    Uma linha (linha, coluna ou diagonal) está aberta para um jogador se não tem
    nenhuma peça do adversário. O saldo é dividido por 9 (uma a mais que as 8
    linhas) para ficar estritamente entre -1 e +1. É uma heurística simples de
    propósito: não enxerga ameaças imediatas nem garfos, o que aparece nos
    experimentos com profundidade baixa.
    """

    DIVISOR = len(LINHAS_VENCEDORAS) + 1

    def avaliar(self, estado: Tabuleiro, jogador: str) -> float:
        saldo = (self._linhas_abertas(estado, jogador)
                 - self._linhas_abertas(estado, adversario(jogador)))
        return saldo / self.DIVISOR

    @staticmethod
    def _linhas_abertas(estado: Tabuleiro, jogador: str) -> int:
        bloqueador = adversario(jogador)
        casas = estado.casas
        return sum(
            all(casas[indice] != bloqueador for indice in linha)
            for linha in LINHAS_VENCEDORAS
        )
