import pytest

from jogo_velha.heuristica import HeuristicaLinhasAbertas
from jogo_velha.jogadores import JogadorMinimaxLimitado
from jogo_velha.jogo import JogoDaVelha
from jogo_velha.tabuleiro import O, Tabuleiro, X

jogo = JogoDaVelha()


def test_para_na_profundidade_maxima():
    ia = JogadorMinimaxLimitado(X, 1, HeuristicaLinhasAbertas())
    assert ia.escolher_jogada(jogo, Tabuleiro()) == 4
    assert ia.contador.nos_expandidos == 9


@pytest.mark.parametrize("profundidade", [1, 2, 3])
def test_prefere_a_vitoria_real_a_heuristica(profundidade):
    ia = JogadorMinimaxLimitado(O, profundidade, HeuristicaLinhasAbertas())
    assert ia.escolher_jogada(jogo, Tabuleiro("XX OO X  ")) == 5
