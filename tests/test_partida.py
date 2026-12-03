"""Testes da classe Partida."""

import random

import pytest

from jogo_velha.jogadores import Jogador, JogadorAleatorio, JogoTabuleiro
from jogo_velha.jogo import JogoDaVelha
from jogo_velha.partida import Partida, RegistroJogada
from jogo_velha.tabuleiro import O, Tabuleiro, X


class JogadorRoteirizado(Jogador):
    """Dublê de teste: joga as casas de uma lista fixa, em ordem."""

    def __init__(self, simbolo: str, casas: list[int]) -> None:
        super().__init__(simbolo)
        self._casas = iter(casas)

    def escolher_jogada(self, jogo: JogoTabuleiro, estado: Tabuleiro) -> int:
        return next(self._casas)


def partida_roteirizada(casas_x: list[int], casas_o: list[int]) -> Partida:
    return Partida(JogoDaVelha(), JogadorRoteirizado(X, casas_x),
                   JogadorRoteirizado(O, casas_o))


def test_vitoria_de_x_na_diagonal() -> None:
    resultado = partida_roteirizada([0, 4, 8], [1, 2]).jogar()
    assert resultado.vencedor == X
    assert not resultado.empate
    assert len(resultado.historico) == 5


def test_vitoria_de_o_na_coluna() -> None:
    resultado = partida_roteirizada([0, 1, 6], [2, 5, 8]).jogar()
    assert resultado.vencedor == O
    assert len(resultado.historico) == 6


def test_empate_com_tabuleiro_cheio() -> None:
    resultado = partida_roteirizada([0, 2, 3, 7, 8], [1, 4, 5, 6]).jogar()
    assert resultado.empate
    assert resultado.estado_final.cheio()


def test_historico_alterna_x_e_o() -> None:
    resultado = partida_roteirizada([0, 2, 3, 7, 8], [1, 4, 5, 6]).jogar()
    simbolos = [registro.simbolo for registro in resultado.historico]
    assert simbolos == [X, O, X, O, X, O, X, O, X]


def test_callback_recebe_cada_jogada() -> None:
    recebidas: list[tuple[str, int]] = []

    def ao_jogar(jogador: Jogador, registro: RegistroJogada) -> None:
        recebidas.append((jogador.simbolo, registro.casa))

    Partida(JogoDaVelha(), JogadorRoteirizado(X, [0, 4, 8]),
            JogadorRoteirizado(O, [1, 2]), ao_jogar).jogar()
    assert recebidas == [(X, 0), (O, 1), (X, 4), (O, 2), (X, 8)]


def test_simbolos_trocados_sao_rejeitados() -> None:
    with pytest.raises(ValueError):
        Partida(JogoDaVelha(), JogadorAleatorio(O), JogadorAleatorio(X))


@pytest.mark.parametrize("semente", range(200))
def test_aleatorio_contra_aleatorio_sempre_termina(semente: int) -> None:
    gerador = random.Random(semente)
    jogo = JogoDaVelha()
    resultado = Partida(jogo, JogadorAleatorio(X, gerador),
                        JogadorAleatorio(O, gerador)).jogar()
    assert jogo.terminal(resultado.estado_final)
    assert 5 <= len(resultado.historico) <= 9
    assert resultado.vencedor == resultado.estado_final.vencedor()
