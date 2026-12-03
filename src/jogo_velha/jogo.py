"""Definição formal de um jogo, como no cap. 5 de Russell e Norvig."""

from abc import ABC, abstractmethod
from typing import Generic, TypeVar

from jogo_velha.tabuleiro import O, Tabuleiro, X, adversario

Estado = TypeVar("Estado")
Acao = TypeVar("Acao")

UTILIDADE_VITORIA = 1
UTILIDADE_DERROTA = -1
UTILIDADE_EMPATE = 0


class Jogo(ABC, Generic[Estado, Acao]):
    """Interface de um jogo de dois jogadores com informação perfeita.

    Os nomes seguem o livro: S0 (estado_inicial), TO-MOVE (jogador_da_vez),
    ACTIONS (acoes), RESULT (resultado), IS-TERMINAL (terminal) e UTILITY (utilidade).
    Os algoritmos de busca só conversam com o jogo por estes métodos.
    """

    @abstractmethod
    def estado_inicial(self) -> Estado:
        """Estado em que a partida começa."""

    @abstractmethod
    def jogador_da_vez(self, estado: Estado) -> str:
        """Símbolo de quem joga no estado."""

    @abstractmethod
    def acoes(self, estado: Estado) -> list[Acao]:
        """Jogadas permitidas no estado."""

    @abstractmethod
    def resultado(self, estado: Estado, acao: Acao) -> Estado:
        """Novo estado após a jogada; o estado original não muda."""

    @abstractmethod
    def terminal(self, estado: Estado) -> bool:
        """True se a partida acabou."""

    @abstractmethod
    def utilidade(self, estado: Estado, jogador: str) -> float:
        """Valor de um estado terminal do ponto de vista do jogador."""


class JogoDaVelha(Jogo[Tabuleiro, int]):
    """Jogo da Velha 3x3: X começa, os jogadores alternam e as ações são casas 0 a 8."""

    def estado_inicial(self) -> Tabuleiro:
        return Tabuleiro()

    def jogador_da_vez(self, estado: Tabuleiro) -> str:
        return X if estado.quantidade(X) == estado.quantidade(O) else O

    def acoes(self, estado: Tabuleiro) -> list[int]:
        return [] if self.terminal(estado) else estado.jogadas_validas()

    def resultado(self, estado: Tabuleiro, acao: int) -> Tabuleiro:
        novo_estado = estado.copia()
        novo_estado.aplicar(acao, self.jogador_da_vez(estado))
        return novo_estado

    def terminal(self, estado: Tabuleiro) -> bool:
        return estado.vencedor() is not None or estado.cheio()

    def utilidade(self, estado: Tabuleiro, jogador: str) -> float:
        """+1 se o jogador venceu, -1 se perdeu e 0 em empate (ou partida em andamento)."""
        vencedor = estado.vencedor()
        if vencedor == jogador:
            return UTILIDADE_VITORIA
        if vencedor == adversario(jogador):
            return UTILIDADE_DERROTA
        return UTILIDADE_EMPATE
