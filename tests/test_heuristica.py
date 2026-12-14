import pytest

from jogo_velha.heuristica import HeuristicaLinhasAbertas
from jogo_velha.tabuleiro import O, Tabuleiro, X


@pytest.mark.parametrize("casas, linhas_a_mais", [
    ("         ", 0),
    ("    X    ", 4),
    ("X        ", 3),
    ("X   O    ", -1),
])
def test_diferenca_de_linhas_abertas(casas, linhas_a_mais):
    estado = Tabuleiro(casas)
    assert HeuristicaLinhasAbertas().avaliar(estado, X) == linhas_a_mais / 9
    assert HeuristicaLinhasAbertas().avaliar(estado, O) == -linhas_a_mais / 9
