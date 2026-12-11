import random

import pytest

from jogo_velha.jogadores import JogadorAlfaBeta, JogadorAleatorio, JogadorMinimax
from jogo_velha.jogo import JogoDaVelha
from jogo_velha.partida import Partida
from jogo_velha.tabuleiro import O, Tabuleiro, X

jogo = JogoDaVelha()


class AberturaFixa(JogadorAlfaBeta):
    def __init__(self, simbolo, abertura):
        super().__init__(simbolo)
        self._abertura = abertura

    def escolher_jogada(self, jogo, estado):
        if estado.casas == "         ":
            return self._abertura
        return super().escolher_jogada(jogo, estado)


@pytest.mark.parametrize("classe", [JogadorMinimax, JogadorAlfaBeta])
@pytest.mark.parametrize("casas, jogada", [
    ("XX OO    ", 2),
    ("X  XO   O", 6),
    ("XX OO X  ", 5),
    ("XXO OX   ", 6),
])
def test_vence_em_uma_jogada(classe, casas, jogada):
    estado = Tabuleiro(casas)
    assert classe(jogo.jogador_da_vez(estado)).escolher_jogada(jogo, estado) == jogada


@pytest.mark.parametrize("classe", [JogadorMinimax, JogadorAlfaBeta])
@pytest.mark.parametrize("casas, jogada", [
    ("XX  O    ", 2),
    ("XO  O   X", 7),
    ("O X X    ", 6),
])
def test_bloqueia_a_vitoria_do_adversario(classe, casas, jogada):
    estado = Tabuleiro(casas)
    assert classe(jogo.jogador_da_vez(estado)).escolher_jogada(jogo, estado) == jogada


@pytest.mark.parametrize("casas", [
    "         ", "X        ", "    X    ", "X   O    ", "X O  X   ", "X  OX    ", "XOX O    ",
])
def test_alfa_beta_joga_igual_ao_minimax_com_menos_nos(casas):
    estado = Tabuleiro(casas)
    simbolo = jogo.jogador_da_vez(estado)
    minimax, alfa_beta = JogadorMinimax(simbolo), JogadorAlfaBeta(simbolo)
    assert alfa_beta.escolher_jogada(jogo, estado) == minimax.escolher_jogada(jogo, estado)
    assert alfa_beta.contador.nos_expandidos < minimax.contador.nos_expandidos


def test_minimax_percorre_a_arvore_completa():
    minimax = JogadorMinimax(X)
    minimax.escolher_jogada(jogo, Tabuleiro())
    assert minimax.contador.nos_expandidos == 549_945


@pytest.mark.parametrize("abertura", range(9))
def test_ia_contra_ia_sempre_empata(abertura):
    assert Partida(jogo, AberturaFixa(X, abertura), JogadorAlfaBeta(O)).jogar() is None


def test_alfa_beta_nunca_perde_para_o_aleatorio():
    random.seed(2026)
    for _ in range(100):
        assert Partida(jogo, JogadorAlfaBeta(X), JogadorAleatorio(O)).jogar() != O
        assert Partida(jogo, JogadorAleatorio(X), JogadorAlfaBeta(O)).jogar() != X
