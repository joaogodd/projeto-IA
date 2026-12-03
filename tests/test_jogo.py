"""Testes da interface Jogo e da implementação JogoDaVelha."""

import pytest

from jogo_velha.jogo import Jogo, JogoDaVelha
from jogo_velha.tabuleiro import JogadaInvalidaError, O, Tabuleiro, X


@pytest.fixture
def jogo() -> JogoDaVelha:
    return JogoDaVelha()


def test_jogo_abstrato_nao_pode_ser_instanciado() -> None:
    with pytest.raises(TypeError):
        Jogo()  # type: ignore[abstract]


def test_estado_inicial_e_tabuleiro_vazio(jogo: JogoDaVelha) -> None:
    assert jogo.estado_inicial() == Tabuleiro()


def test_x_comeca(jogo: JogoDaVelha) -> None:
    assert jogo.jogador_da_vez(jogo.estado_inicial()) == X


def test_jogadores_alternam(jogo: JogoDaVelha) -> None:
    estado = jogo.estado_inicial()
    esperados = [X, O, X, O, X]
    for casa, esperado in zip([0, 4, 8, 2, 6], esperados):
        assert jogo.jogador_da_vez(estado) == esperado
        estado = jogo.resultado(estado, casa)


def test_resultado_marca_jogador_da_vez_sem_alterar_original(jogo: JogoDaVelha) -> None:
    inicial = jogo.estado_inicial()
    depois_x = jogo.resultado(inicial, 4)
    depois_o = jogo.resultado(depois_x, 0)
    assert inicial == Tabuleiro()
    assert depois_x.casas[4] == X
    assert depois_o.casas[0] == O


def test_resultado_em_casa_ocupada_gera_erro(jogo: JogoDaVelha) -> None:
    estado = jogo.resultado(jogo.estado_inicial(), 4)
    with pytest.raises(JogadaInvalidaError):
        jogo.resultado(estado, 4)


def test_acoes_sao_as_casas_vazias(jogo: JogoDaVelha) -> None:
    assert jogo.acoes(Tabuleiro("XO X O   ")) == [2, 4, 6, 7, 8]


def test_sem_acoes_em_estado_terminal(jogo: JogoDaVelha) -> None:
    assert jogo.acoes(Tabuleiro("XXXOO    ")) == []


@pytest.mark.parametrize("casas, esperado", [
    ("XXXOO    ", True),    # vitória de X
    ("OOOXX X  ", True),    # vitória de O
    ("XOXXOOOXX", True),    # empate
    ("XO       ", False),   # em andamento
    ("         ", False),
])
def test_terminal(jogo: JogoDaVelha, casas: str, esperado: bool) -> None:
    assert jogo.terminal(Tabuleiro(casas)) is esperado


@pytest.mark.parametrize("casas, jogador, esperado", [
    ("XXXOO    ", X, 1),
    ("XXXOO    ", O, -1),
    ("OOOXX X  ", O, 1),
    ("OOOXX X  ", X, -1),
    ("XOXXOOOXX", X, 0),
    ("XOXXOOOXX", O, 0),
])
def test_utilidade(jogo: JogoDaVelha, casas: str, jogador: str, esperado: int) -> None:
    assert jogo.utilidade(Tabuleiro(casas), jogador) == esperado
