import random

import pytest

from jogo_velha import (LINHAS_VITORIA, JogadorAlfaBeta, JogadorAleatorio, JogadorMinimax,
                        Tabuleiro, jogar_partida)


def vez(tabuleiro):
    return "X" if len(tabuleiro.livres()) % 2 == 1 else "O"


class AberturaFixa(JogadorAlfaBeta):
    def __init__(self, simbolo, abertura):
        super().__init__(simbolo)
        self.abertura = abertura

    def escolher(self, tabuleiro):
        if len(tabuleiro.livres()) == 9:
            return self.abertura
        return super().escolher(tabuleiro)


@pytest.mark.parametrize("casa", [0, 9])
def test_jogada_em_casa_ocupada_ou_fora_do_tabuleiro_gera_erro(casa):
    tabuleiro = Tabuleiro("X        ")
    with pytest.raises(ValueError):
        tabuleiro.jogar(casa, "O")


@pytest.mark.parametrize("linha", LINHAS_VITORIA)
@pytest.mark.parametrize("simbolo", ["X", "O"])
def test_vitoria_em_linhas_colunas_e_diagonais(linha, simbolo):
    tabuleiro = Tabuleiro()
    for casa in linha:
        tabuleiro.jogar(casa, simbolo)
    assert tabuleiro.vencedor() == simbolo
    assert tabuleiro.terminou()


def test_empate_com_tabuleiro_cheio():
    tabuleiro = Tabuleiro("XOXXOOOXX")
    assert tabuleiro.vencedor() is None
    assert tabuleiro.terminou()


def test_desfazer_libera_a_casa():
    tabuleiro = Tabuleiro()
    tabuleiro.jogar(4, "X")
    tabuleiro.desfazer(4)
    assert tabuleiro.livres() == list(range(9))


@pytest.mark.parametrize("classe", [JogadorMinimax, JogadorAlfaBeta])
@pytest.mark.parametrize("casas, jogada", [
    ("XX OO    ", 2),
    ("X  XO   O", 6),
    ("XX OO X  ", 5),
    ("XXO OX   ", 6),
])
def test_vence_em_uma_jogada(classe, casas, jogada):
    tabuleiro = Tabuleiro(casas)
    assert classe(vez(tabuleiro)).escolher(tabuleiro) == jogada


@pytest.mark.parametrize("classe", [JogadorMinimax, JogadorAlfaBeta])
@pytest.mark.parametrize("casas, jogada", [
    ("XX  O    ", 2),
    ("XO  O   X", 7),
    ("O X X    ", 6),
])
def test_bloqueia_a_vitoria_do_adversario(classe, casas, jogada):
    tabuleiro = Tabuleiro(casas)
    assert classe(vez(tabuleiro)).escolher(tabuleiro) == jogada


@pytest.mark.parametrize("casas", [
    "         ", "X        ", "    X    ", "X   O    ", "X O  X   ", "X  OX    ", "XOX O    ",
])
def test_alfa_beta_joga_igual_ao_minimax_com_menos_nos(casas):
    tabuleiro = Tabuleiro(casas)
    minimax, alfa_beta = JogadorMinimax(vez(tabuleiro)), JogadorAlfaBeta(vez(tabuleiro))
    assert alfa_beta.escolher(tabuleiro) == minimax.escolher(tabuleiro)
    assert alfa_beta.nos < minimax.nos


def test_minimax_percorre_a_arvore_completa():
    minimax = JogadorMinimax("X")
    minimax.escolher(Tabuleiro())
    assert minimax.nos == 549_945


@pytest.mark.parametrize("abertura", range(9))
def test_ia_contra_ia_sempre_empata(abertura):
    assert jogar_partida(AberturaFixa("X", abertura), JogadorAlfaBeta("O")) is None


def test_alfa_beta_nunca_perde_para_o_aleatorio():
    random.seed(2026)
    for _ in range(100):
        assert jogar_partida(JogadorAlfaBeta("X"), JogadorAleatorio("O")) != "O"
        assert jogar_partida(JogadorAleatorio("X"), JogadorAlfaBeta("O")) != "X"
