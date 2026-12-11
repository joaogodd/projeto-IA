from jogo_velha.contador import ContadorNos


def test_incrementar_e_zerar():
    contador = ContadorNos()
    assert contador.nos_expandidos == 0
    contador.incrementar()
    contador.incrementar()
    assert contador.nos_expandidos == 2
    contador.zerar()
    assert contador.nos_expandidos == 0
