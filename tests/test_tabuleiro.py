import pytest

from jogo_velha.tabuleiro import LINHAS_VENCEDORAS, O, Tabuleiro, X


@pytest.mark.parametrize("casa", [0, -1, 9])
def test_casa_ocupada_ou_fora_do_tabuleiro_gera_erro(casa):
    with pytest.raises(ValueError):
        Tabuleiro("X        ").aplicar(casa, O)


@pytest.mark.parametrize("linha", LINHAS_VENCEDORAS)
def test_vitoria_em_linhas_colunas_e_diagonais(linha):
    tabuleiro = Tabuleiro()
    for casa in linha:
        tabuleiro.aplicar(casa, X)
    assert tabuleiro.vencedor() == X


def test_empate_enche_o_tabuleiro_sem_vencedor():
    tabuleiro = Tabuleiro("XOXXOOOXX")
    assert tabuleiro.cheio()
    assert tabuleiro.vencedor() is None
