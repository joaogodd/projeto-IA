from collections.abc import Callable

from jogo_velha.jogadores import Jogador
from jogo_velha.jogo import Jogo
from jogo_velha.tabuleiro import O, Tabuleiro, X


class Partida:
    def __init__(self, jogo: Jogo, jogador_x: Jogador, jogador_o: Jogador,
                 ao_jogar: Callable | None = None) -> None:
        self._jogo = jogo
        self._jogadores = {X: jogador_x, O: jogador_o}
        self._ao_jogar = ao_jogar
        self.historico: list[int] = []

    def jogar(self) -> str | None:
        estado = Tabuleiro()
        while not self._jogo.terminal(estado):
            jogador = self._jogadores[self._jogo.jogador_da_vez(estado)]
            casa = jogador.escolher_jogada(self._jogo, estado)
            estado = self._jogo.resultado(estado, casa)
            self.historico.append(casa)
            if self._ao_jogar:
                self._ao_jogar(jogador, casa, estado)
        return estado.vencedor()
