import random

from jogo_velha.jogadores import JogadorAleatorio
from jogo_velha.jogo import JogoDaVelha
from jogo_velha.partida import Partida
from jogo_velha.tabuleiro import O, X


def test_aleatorio_contra_aleatorio_sempre_termina():
    random.seed(0)
    for _ in range(200):
        partida = Partida(JogoDaVelha(), JogadorAleatorio(X), JogadorAleatorio(O))
        assert partida.jogar() in (X, O, None)
        assert 5 <= len(partida.historico) <= 9
