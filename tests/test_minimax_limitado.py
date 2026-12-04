"""Testes do JogadorMinimaxLimitado (Alfa-Beta com profundidade máxima e heurística)."""

import pytest

from jogo_velha.heuristica import HeuristicaLinhasAbertas
from jogo_velha.jogadores import JogadorAlfaBeta, JogadorMinimaxLimitado
from jogo_velha.jogo import JogoDaVelha
from jogo_velha.tabuleiro import O, Tabuleiro, X


def limitado(simbolo: str, profundidade: int) -> JogadorMinimaxLimitado:
    return JogadorMinimaxLimitado(simbolo, profundidade, HeuristicaLinhasAbertas())


@pytest.fixture
def jogo() -> JogoDaVelha:
    return JogoDaVelha()


@pytest.mark.parametrize("casas, simbolo", [("XX OO    ", X), ("XX OO X  ", O)])
def test_profundidade_um_ja_enxerga_vitoria_imediata(
    jogo: JogoDaVelha, casas: str, simbolo: str
) -> None:
    estado = Tabuleiro(casas)
    jogada = limitado(simbolo, 1).escolher_jogada(jogo, estado)
    assert jogo.resultado(estado, jogada).vencedor() == simbolo


def test_profundidade_um_expande_so_os_filhos_da_raiz(jogo: JogoDaVelha) -> None:
    jogador = limitado(X, 1)
    jogador.escolher_jogada(jogo, jogo.estado_inicial())
    assert jogador.contador.nos_expandidos == 9


def test_profundidade_um_prefere_o_centro_no_tabuleiro_vazio(jogo: JogoDaVelha) -> None:
    assert limitado(X, 1).escolher_jogada(jogo, jogo.estado_inicial()) == 4


def test_profundidade_baixa_expande_menos_que_alfa_beta_completo(
    jogo: JogoDaVelha
) -> None:
    raso, completo = limitado(X, 2), JogadorAlfaBeta(X)
    raso.escolher_jogada(jogo, jogo.estado_inicial())
    completo.escolher_jogada(jogo, jogo.estado_inicial())
    assert raso.contador.nos_expandidos < completo.contador.nos_expandidos


@pytest.mark.parametrize("casas", ["X        ", "X   O    ", "XO  X   O", "XOX O    "])
def test_profundidade_total_equivale_ao_alfa_beta_completo(
    jogo: JogoDaVelha, casas: str
) -> None:
    estado = Tabuleiro(casas)
    simbolo = jogo.jogador_da_vez(estado)
    assert (limitado(simbolo, 9).valores_das_jogadas(jogo, estado)
            == JogadorAlfaBeta(simbolo).valores_das_jogadas(jogo, estado))


def test_vitoria_real_vale_mais_que_qualquer_estimativa(jogo: JogoDaVelha) -> None:
    # Com profundidade 3, O vê a vitória em 1 (casa 5) e não troca por um estado
    # que a heurística avalie bem.
    estado = Tabuleiro("XX OO X  ")
    valores = limitado(O, 3).valores_das_jogadas(jogo, estado)
    assert max(valores, key=valores.get) == 5
    assert all(valor < 1 for casa, valor in valores.items() if casa != 5)
