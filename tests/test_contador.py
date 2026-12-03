"""Testes do ContadorNos."""

from jogo_velha.contador import ContadorNos


def test_contador_comeca_em_zero() -> None:
    assert ContadorNos().nos_expandidos == 0


def test_incrementar_e_zerar() -> None:
    contador = ContadorNos()
    for _ in range(5):
        contador.incrementar()
    assert contador.nos_expandidos == 5
    contador.zerar()
    assert contador.nos_expandidos == 0
