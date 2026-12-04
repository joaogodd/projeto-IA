"""Testes da HeuristicaLinhasAbertas."""

import pytest

from jogo_velha.heuristica import Heuristica, HeuristicaLinhasAbertas
from jogo_velha.jogo import JogoDaVelha
from jogo_velha.tabuleiro import O, Tabuleiro, X


@pytest.fixture
def heuristica() -> HeuristicaLinhasAbertas:
    return HeuristicaLinhasAbertas()


def estados_nao_terminais_alcancaveis() -> list[Tabuleiro]:
    """Todos os estados não terminais que podem surgir numa partida."""
    jogo = JogoDaVelha()
    vistos: dict[str, Tabuleiro] = {}
    pendentes = [jogo.estado_inicial()]
    while pendentes:
        estado = pendentes.pop()
        chave = "".join(estado.casas)
        if chave in vistos or jogo.terminal(estado):
            continue
        vistos[chave] = estado
        pendentes.extend(jogo.resultado(estado, acao) for acao in jogo.acoes(estado))
    return list(vistos.values())


def test_heuristica_e_abstrata() -> None:
    with pytest.raises(TypeError):
        Heuristica()  # type: ignore[abstract]


def test_tabuleiro_vazio_vale_zero(heuristica: HeuristicaLinhasAbertas) -> None:
    assert heuristica.avaliar(Tabuleiro(), X) == 0


def test_centro_bloqueia_quatro_linhas_do_adversario(
    heuristica: HeuristicaLinhasAbertas
) -> None:
    # X tem as 8 linhas abertas; O perde as 4 que passam pelo centro.
    assert heuristica.avaliar(Tabuleiro("    X    "), X) == pytest.approx(4 / 9)


def test_centro_vale_mais_que_canto_que_vale_mais_que_borda(
    heuristica: HeuristicaLinhasAbertas
) -> None:
    centro = heuristica.avaliar(Tabuleiro("    X    "), X)
    canto = heuristica.avaliar(Tabuleiro("X        "), X)
    borda = heuristica.avaliar(Tabuleiro(" X       "), X)
    assert centro > canto > borda > 0


@pytest.mark.parametrize("casas", ["X   O    ", "XO  X    ", "XX OO    ", "O X X  O "])
def test_heuristica_e_simetrica_entre_jogadores(
    heuristica: HeuristicaLinhasAbertas, casas: str
) -> None:
    estado = Tabuleiro(casas)
    assert heuristica.avaliar(estado, X) == -heuristica.avaliar(estado, O)


def test_valor_fica_estritamente_entre_menos_um_e_um(
    heuristica: HeuristicaLinhasAbertas
) -> None:
    estados = estados_nao_terminais_alcancaveis()
    assert len(estados) == 4520
    for estado in estados:
        for jogador in (X, O):
            assert -1 < heuristica.avaliar(estado, jogador) < 1
