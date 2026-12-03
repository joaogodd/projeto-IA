"""Condução de uma partida entre dois jogadores quaisquer."""

from collections.abc import Callable
from dataclasses import dataclass, field

from jogo_velha.jogadores import Jogador, JogoTabuleiro
from jogo_velha.tabuleiro import O, Tabuleiro, X


@dataclass(frozen=True)
class RegistroJogada:
    """Uma jogada do histórico: quem jogou, onde e como ficou o tabuleiro."""

    simbolo: str
    casa: int
    estado: Tabuleiro


@dataclass(frozen=True)
class ResultadoPartida:
    """Desfecho da partida: vencedor (None em empate) e histórico completo."""

    vencedor: str | None
    estado_final: Tabuleiro
    historico: list[RegistroJogada] = field(default_factory=list)

    @property
    def empate(self) -> bool:
        return self.vencedor is None


AoJogar = Callable[[Jogador, RegistroJogada], None]


class Partida:
    """Alterna os jogadores até o fim do jogo, sem saber de que tipo cada um é."""

    def __init__(self, jogo: JogoTabuleiro, jogador_x: Jogador, jogador_o: Jogador,
                 ao_jogar: AoJogar | None = None) -> None:
        if jogador_x.simbolo != X or jogador_o.simbolo != O:
            raise ValueError("O primeiro jogador deve usar X e o segundo, O.")
        self._jogo = jogo
        self._jogadores = {X: jogador_x, O: jogador_o}
        self._ao_jogar = ao_jogar

    def jogar(self) -> ResultadoPartida:
        """Joga do estado inicial até um estado terminal e devolve o resultado."""
        estado = self._jogo.estado_inicial()
        historico: list[RegistroJogada] = []
        while not self._jogo.terminal(estado):
            estado = self._executar_turno(estado, historico)
        return ResultadoPartida(self._vencedor(estado), estado, historico)

    def _executar_turno(self, estado: Tabuleiro,
                        historico: list[RegistroJogada]) -> Tabuleiro:
        jogador = self._jogadores[self._jogo.jogador_da_vez(estado)]
        casa = jogador.escolher_jogada(self._jogo, estado)
        novo_estado = self._jogo.resultado(estado, casa)
        registro = RegistroJogada(jogador.simbolo, casa, novo_estado)
        historico.append(registro)
        if self._ao_jogar:
            self._ao_jogar(jogador, registro)
        return novo_estado

    def _vencedor(self, estado: Tabuleiro) -> str | None:
        """Usa a utilidade do jogo para saber quem ganhou, sem olhar o tabuleiro."""
        utilidade_x = self._jogo.utilidade(estado, X)
        if utilidade_x > 0:
            return X
        if utilidade_x < 0:
            return O
        return None
