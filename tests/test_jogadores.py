"""Testes dos jogadores humano e aleatório e da hierarquia dos agentes."""

import random

import pytest

from jogo_velha.heuristica import Heuristica
from jogo_velha.jogadores import (
    Jogador,
    JogadorAlfaBeta,
    JogadorAleatorio,
    JogadorHumano,
    JogadorMinimax,
    JogadorMinimaxLimitado,
)
from jogo_velha.jogo import JogoDaVelha
from jogo_velha.tabuleiro import JogadaInvalidaError, O, Tabuleiro, X


class HeuristicaNula(Heuristica):
    def avaliar(self, estado: Tabuleiro, jogador: str) -> float:
        return 0.0


def entradas_roteirizadas(*respostas: str):
    """Simula o teclado devolvendo as respostas em ordem."""
    fila = iter(respostas)
    return lambda _mensagem: next(fila)


@pytest.fixture
def jogo() -> JogoDaVelha:
    return JogoDaVelha()


def test_jogador_abstrato_nao_pode_ser_instanciado() -> None:
    with pytest.raises(TypeError):
        Jogador(X)  # type: ignore[abstract]


def test_simbolo_invalido_e_rejeitado() -> None:
    with pytest.raises(JogadaInvalidaError):
        JogadorAleatorio("Z")


def test_nome_inclui_descricao_e_simbolo() -> None:
    assert JogadorAleatorio(O).nome == "Aleatório (O)"


def test_aleatorio_sempre_escolhe_casa_livre(jogo: JogoDaVelha) -> None:
    estado = Tabuleiro("XOXOX    ")
    jogador = JogadorAleatorio(O, random.Random(0))
    for _ in range(50):
        assert jogador.escolher_jogada(jogo, estado) in estado.jogadas_validas()


def test_aleatorio_com_mesma_semente_repete_escolhas(jogo: JogoDaVelha) -> None:
    estado = jogo.estado_inicial()
    primeiro = JogadorAleatorio(X, random.Random(42))
    segundo = JogadorAleatorio(X, random.Random(42))
    escolhas_1 = [primeiro.escolher_jogada(jogo, estado) for _ in range(20)]
    escolhas_2 = [segundo.escolher_jogada(jogo, estado) for _ in range(20)]
    assert escolhas_1 == escolhas_2


def test_humano_converte_numero_de_1_a_9_para_indice(jogo: JogoDaVelha) -> None:
    humano = JogadorHumano(X, entrada=entradas_roteirizadas("5"), saida=lambda _: None)
    assert humano.escolher_jogada(jogo, jogo.estado_inicial()) == 4


def test_humano_repete_pergunta_ate_jogada_valida(jogo: JogoDaVelha) -> None:
    mensagens: list[str] = []
    humano = JogadorHumano(
        O, entrada=entradas_roteirizadas("abc", "0", "1", "10", "2"), saida=mensagens.append
    )
    estado = Tabuleiro("X        ")  # casa 1 ocupada
    assert humano.escolher_jogada(jogo, estado) == 1
    assert sum("inválida" in mensagem for mensagem in mensagens) == 4


def test_humano_ve_grade_com_casas_livres_numeradas(jogo: JogoDaVelha) -> None:
    mensagens: list[str] = []
    humano = JogadorHumano(O, entrada=entradas_roteirizadas("2"), saida=mensagens.append)
    humano.escolher_jogada(jogo, Tabuleiro("X        "))
    assert mensagens[0].splitlines()[1] == "X | 2 | 3"


def test_hierarquia_dos_agentes_de_busca() -> None:
    assert issubclass(JogadorMinimax, Jogador)
    assert issubclass(JogadorAlfaBeta, JogadorMinimax)
    assert issubclass(JogadorMinimaxLimitado, JogadorAlfaBeta)


def test_agentes_compartilham_contador_injetado() -> None:
    minimax = JogadorMinimax(X)
    alfa_beta = JogadorAlfaBeta(O, minimax.contador)
    assert alfa_beta.contador is minimax.contador


def test_minimax_limitado_exige_profundidade_positiva() -> None:
    with pytest.raises(ValueError):
        JogadorMinimaxLimitado(X, profundidade_max=0, heuristica=HeuristicaNula())


def test_minimax_limitado_mostra_profundidade_no_nome() -> None:
    jogador = JogadorMinimaxLimitado(X, profundidade_max=2, heuristica=HeuristicaNula())
    assert jogador.nome == "Minimax limitado p=2 (X)"
