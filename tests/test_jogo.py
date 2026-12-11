import pytest

from jogo_velha.jogo import Jogo, JogoDaVelha
from jogo_velha.tabuleiro import O, Tabuleiro, X

jogo = JogoDaVelha()


def test_jogo_e_abstrato():
    with pytest.raises(TypeError):
        Jogo()


def test_x_comeca_e_os_jogadores_alternam():
    estado = Tabuleiro()
    for casa, simbolo in [(0, X), (4, O), (8, X), (2, O)]:
        assert jogo.jogador_da_vez(estado) == simbolo
        estado = jogo.resultado(estado, casa)


def test_acoes_sao_as_casas_vazias():
    assert jogo.acoes(Tabuleiro("XO X O   ")) == [2, 4, 6, 7, 8]


def test_resultado_nao_altera_o_estado_original():
    original = Tabuleiro()
    assert jogo.resultado(original, 4).casas == "    X    "
    assert original.casas == "         "


@pytest.mark.parametrize("casas, terminal, utilidade_x", [
    ("XXXOO    ", True, 1),
    ("OOOXX X  ", True, -1),
    ("XOXXOOOXX", True, 0),
    ("XO       ", False, 0),
])
def test_terminal_e_utilidade(casas, terminal, utilidade_x):
    estado = Tabuleiro(casas)
    assert jogo.terminal(estado) == terminal
    assert jogo.utilidade(estado, X) == utilidade_x
    assert jogo.utilidade(estado, O) == -utilidade_x
