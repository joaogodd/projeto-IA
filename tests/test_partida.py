import random

import pytest

from jogo_velha.jogadores import Jogador, JogadorAleatorio
from jogo_velha.jogo import JogoDaVelha
from jogo_velha.partida import Partida
from jogo_velha.tabuleiro import O, X


class JogadorRoteirizado(Jogador):
    def __init__(self, simbolo, casas):
        super().__init__(simbolo)
        self._casas = iter(casas)

    def escolher_jogada(self, jogo, estado):
        return next(self._casas)


@pytest.mark.parametrize("casas_x, casas_o, vencedor, historico", [
    ([0, 4, 8], [1, 2], X, [0, 1, 4, 2, 8]),
    ([0, 1, 6], [2, 5, 8], O, [0, 2, 1, 5, 6, 8]),
    ([0, 2, 3, 7, 8], [1, 4, 5, 6], None, [0, 1, 2, 4, 3, 5, 7, 6, 8]),
])
def test_vencedor_e_historico(casas_x, casas_o, vencedor, historico):
    partida = Partida(JogoDaVelha(), JogadorRoteirizado(X, casas_x), JogadorRoteirizado(O, casas_o))
    assert partida.jogar() == vencedor
    assert partida.historico == historico


def test_aleatorio_contra_aleatorio_sempre_termina():
    random.seed(0)
    for _ in range(200):
        partida = Partida(JogoDaVelha(), JogadorAleatorio(X), JogadorAleatorio(O))
        assert partida.jogar() in (X, O, None)
        assert 5 <= len(partida.historico) <= 9
