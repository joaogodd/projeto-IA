import pytest

from jogo_velha.tabuleiro import LINHAS_VENCEDORAS, O, Tabuleiro, X


def test_tabuleiro_novo_tem_nove_jogadas_validas():
    assert Tabuleiro().jogadas_validas() == list(range(9))


def test_aplicar_ocupa_a_casa():
    tabuleiro = Tabuleiro()
    tabuleiro.aplicar(4, X)
    assert tabuleiro.casas == "    X    "
    assert 4 not in tabuleiro.jogadas_validas()


@pytest.mark.parametrize("casa", [0, -1, 9])
def test_casa_ocupada_ou_fora_do_tabuleiro_gera_erro(casa):
    with pytest.raises(ValueError):
        Tabuleiro("X        ").aplicar(casa, O)


@pytest.mark.parametrize("linha", LINHAS_VENCEDORAS)
@pytest.mark.parametrize("simbolo", [X, O])
def test_vitoria_em_linhas_colunas_e_diagonais(linha, simbolo):
    tabuleiro = Tabuleiro()
    for casa in linha:
        tabuleiro.aplicar(casa, simbolo)
    assert tabuleiro.vencedor() == simbolo


@pytest.mark.parametrize("casas", ["         ", "XX OO    ", "XOX      "])
def test_sem_vencedor(casas):
    assert Tabuleiro(casas).vencedor() is None


def test_empate_enche_o_tabuleiro_sem_vencedor():
    tabuleiro = Tabuleiro("XOXXOOOXX")
    assert tabuleiro.cheio()
    assert tabuleiro.vencedor() is None


def test_copia_nao_altera_o_original():
    original = Tabuleiro()
    original.copia().aplicar(0, X)
    assert original.casas == "         "


def test_texto_numera_as_casas_livres():
    assert str(Tabuleiro("X   O    ")).splitlines()[::2] == ["X | 2 | 3", "4 | O | 6", "7 | 8 | 9"]
