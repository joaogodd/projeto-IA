from abc import ABC, abstractmethod

from jogo_velha.tabuleiro import O, Tabuleiro, X


class Jogo(ABC):
    @abstractmethod
    def jogador_da_vez(self, estado: Tabuleiro) -> str: ...

    @abstractmethod
    def acoes(self, estado: Tabuleiro) -> list[int]: ...

    @abstractmethod
    def resultado(self, estado: Tabuleiro, acao: int) -> Tabuleiro: ...

    @abstractmethod
    def terminal(self, estado: Tabuleiro) -> bool: ...

    @abstractmethod
    def utilidade(self, estado: Tabuleiro, jogador: str) -> int: ...


class JogoDaVelha(Jogo):
    def jogador_da_vez(self, estado: Tabuleiro) -> str:
        return X if len(estado.jogadas_validas()) % 2 == 1 else O

    def acoes(self, estado: Tabuleiro) -> list[int]:
        return estado.jogadas_validas()

    def resultado(self, estado: Tabuleiro, acao: int) -> Tabuleiro:
        novo = estado.copia()
        novo.aplicar(acao, self.jogador_da_vez(estado))
        return novo

    def terminal(self, estado: Tabuleiro) -> bool:
        return estado.vencedor() is not None or estado.cheio()

    def utilidade(self, estado: Tabuleiro, jogador: str) -> int:
        vencedor = estado.vencedor()
        if vencedor is None:
            return 0
        return 1 if vencedor == jogador else -1
