import pytest

from jogo_velha.heuristica import HeuristicaLinhasAbertas
from jogo_velha.jogadores import JogadorAlfaBeta, JogadorMinimaxLimitado
from jogo_velha.jogo import JogoDaVelha
from jogo_velha.tabuleiro import O, Tabuleiro, X

jogo = JogoDaVelha()


def limitado(simbolo, profundidade):
    return JogadorMinimaxLimitado(simbolo, profundidade, HeuristicaLinhasAbertas())


@pytest.mark.parametrize("profundidade", [1, 2, 3])
def test_prefere_a_vitoria_real_a_heuristica(profundidade):
    assert limitado(O, profundidade).escolher_jogada(jogo, Tabuleiro("XX OO X  ")) == 5


def test_profundidade_um_avalia_so_as_nove_jogadas_e_escolhe_o_centro():
    ia = limitado(X, 1)
    assert ia.escolher_jogada(jogo, Tabuleiro()) == 4
    assert ia.contador.nos_expandidos == 9


@pytest.mark.parametrize("casas", ["         ", "X        ", "X   O    ", "XOX O    "])
def test_profundidade_total_joga_igual_ao_alfa_beta(casas):
    estado = Tabuleiro(casas)
    simbolo = jogo.jogador_da_vez(estado)
    esperada = JogadorAlfaBeta(simbolo).escolher_jogada(jogo, estado)
    assert limitado(simbolo, 9).escolher_jogada(jogo, estado) == esperada
