"""Testes da classe Tabuleiro."""

import pytest

from jogo_velha.tabuleiro import (
    LINHAS_VENCEDORAS,
    VAZIO,
    JogadaInvalidaError,
    O,
    Tabuleiro,
    X,
    adversario,
)


def test_tabuleiro_novo_e_impresso_vazio() -> None:
    texto = str(Tabuleiro())
    assert len(texto.splitlines()) == 5
    assert X not in texto and O not in texto


def test_tabuleiro_novo_tem_nove_jogadas_validas() -> None:
    assert Tabuleiro().jogadas_validas() == list(range(9))


def test_aplicar_marca_casa_e_remove_das_jogadas_validas() -> None:
    tabuleiro = Tabuleiro()
    tabuleiro.aplicar(4, X)
    assert tabuleiro.casas[4] == X
    assert 4 not in tabuleiro.jogadas_validas()
    assert len(tabuleiro.jogadas_validas()) == 8


def test_jogada_em_casa_ocupada_gera_erro() -> None:
    tabuleiro = Tabuleiro()
    tabuleiro.aplicar(0, X)
    with pytest.raises(JogadaInvalidaError):
        tabuleiro.aplicar(0, O)


@pytest.mark.parametrize("casa", [-1, 9, 42])
def test_jogada_fora_do_tabuleiro_gera_erro(casa: int) -> None:
    with pytest.raises(JogadaInvalidaError):
        Tabuleiro().aplicar(casa, X)


def test_simbolo_invalido_gera_erro() -> None:
    with pytest.raises(JogadaInvalidaError):
        Tabuleiro().aplicar(0, "Z")


@pytest.mark.parametrize("casas", ["XXXX", "XXXXXXXXXX", "XO?      "])
def test_construtor_rejeita_casas_invalidas(casas: str) -> None:
    with pytest.raises(ValueError):
        Tabuleiro(casas)


@pytest.mark.parametrize("linha", LINHAS_VENCEDORAS)
@pytest.mark.parametrize("simbolo", [X, O])
def test_detecta_vitoria_em_linhas_colunas_e_diagonais(
    linha: tuple[int, int, int], simbolo: str
) -> None:
    tabuleiro = Tabuleiro()
    for casa in linha:
        tabuleiro.aplicar(casa, simbolo)
    assert tabuleiro.vencedor() == simbolo


def test_sem_vencedor_com_linha_incompleta() -> None:
    assert Tabuleiro("XX OO    ").vencedor() is None


def test_linha_mista_nao_vence() -> None:
    assert Tabuleiro("XOX      ").vencedor() is None


def test_empate_tabuleiro_cheio_sem_vencedor() -> None:
    tabuleiro = Tabuleiro("XOXXOOOXX")
    assert tabuleiro.cheio()
    assert tabuleiro.vencedor() is None


def test_tabuleiro_com_casa_vazia_nao_esta_cheio() -> None:
    assert not Tabuleiro("XOXXOOOX ").cheio()


def test_copia_e_independente_do_original() -> None:
    original = Tabuleiro()
    copia = original.copia()
    copia.aplicar(0, X)
    assert original.casas[0] == VAZIO
    assert copia != original


def test_casas_nao_permite_alteracao_externa() -> None:
    tabuleiro = Tabuleiro()
    with pytest.raises(TypeError):
        tabuleiro.casas[0] = X  # type: ignore[index]


def test_quantidade_conta_simbolos() -> None:
    tabuleiro = Tabuleiro("XOX  O   ")
    assert tabuleiro.quantidade(X) == 2
    assert tabuleiro.quantidade(O) == 2


def test_adversario() -> None:
    assert adversario(X) == O
    assert adversario(O) == X
