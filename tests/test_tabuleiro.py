"""Testes da classe Tabuleiro."""

from jogo_velha import Tabuleiro


def test_tabuleiro_novo_e_impresso_vazio() -> None:
    texto = str(Tabuleiro())
    linhas = texto.splitlines()
    assert len(linhas) == 5
    assert "X" not in texto and "O" not in texto
