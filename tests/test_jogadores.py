import pytest

from jogo_velha.jogadores import Jogador, JogadorAleatorio, JogadorHumano
from jogo_velha.jogo import JogoDaVelha
from jogo_velha.tabuleiro import O, Tabuleiro, X

jogo = JogoDaVelha()


def test_jogador_e_abstrato():
    with pytest.raises(TypeError):
        Jogador(X)


def test_aleatorio_sempre_escolhe_casa_livre():
    estado = Tabuleiro("XOXOX    ")
    for _ in range(50):
        assert JogadorAleatorio(O).escolher_jogada(jogo, estado) in [5, 6, 7, 8]


def test_humano_repete_a_pergunta_ate_a_jogada_ser_valida(monkeypatch):
    respostas = iter(["abc", "0", "1", "10", "2"])
    monkeypatch.setattr("builtins.input", lambda _: next(respostas))
    assert JogadorHumano(O).escolher_jogada(jogo, Tabuleiro("X        ")) == 1
    assert next(respostas, None) is None
