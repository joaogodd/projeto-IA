"""Testes do núcleo de busca competitiva: Minimax e Alfa-Beta."""

import random

import pytest

from jogo_velha.jogadores import (
    Jogador,
    JogadorAlfaBeta,
    JogadorAleatorio,
    JogadorMinimax,
    JogoTabuleiro,
)
from jogo_velha.jogo import JogoDaVelha
from jogo_velha.partida import Partida
from jogo_velha.tabuleiro import O, Tabuleiro, X

AGENTES_OTIMOS = [JogadorMinimax, JogadorAlfaBeta]

# Total de nós da árvore completa do Jogo da Velha (sem contar a raiz).
NOS_ARVORE_COMPLETA = 549_945

# Estados de meio de partida para comparar os dois algoritmos.
ESTADOS_DE_COMPARACAO = [
    "X        ",
    "    X    ",
    "X   O    ",
    "XO       ",
    "X O  X   ",
    "XX OO    ",
    "X  OX    ",
    "XO  X   O",
    " X  O  X ",
    "XOX O    ",
]


class AberturaFixa(Jogador):
    """Dublê de teste: faz uma primeira jogada fixa e depois joga como outro agente."""

    def __init__(self, abertura: int, agente: Jogador) -> None:
        super().__init__(agente.simbolo)
        self._abertura: int | None = abertura
        self._agente = agente

    def escolher_jogada(self, jogo: JogoTabuleiro, estado: Tabuleiro) -> int:
        if self._abertura is not None:
            jogada, self._abertura = self._abertura, None
            return jogada
        return self._agente.escolher_jogada(jogo, estado)


@pytest.fixture
def jogo() -> JogoDaVelha:
    return JogoDaVelha()


@pytest.fixture(scope="module")
def buscas_no_tabuleiro_vazio() -> tuple[JogadorMinimax, JogadorAlfaBeta, int, int]:
    """Roda cada algoritmo uma vez no tabuleiro vazio (a busca mais cara)."""
    jogo = JogoDaVelha()
    minimax, alfa_beta = JogadorMinimax(X), JogadorAlfaBeta(X)
    jogada_minimax = minimax.escolher_jogada(jogo, jogo.estado_inicial())
    jogada_alfa_beta = alfa_beta.escolher_jogada(jogo, jogo.estado_inicial())
    return minimax, alfa_beta, jogada_minimax, jogada_alfa_beta


@pytest.mark.parametrize("classe", AGENTES_OTIMOS)
@pytest.mark.parametrize("casas, simbolo", [
    ("XX OO    ", X),   # X fecha a linha de cima (casa 2)
    ("X  XO   O", X),   # X fecha a coluna da esquerda (casa 6)
    ("XX OO X  ", O),   # O fecha a linha do meio em vez de bloquear X
    ("XXO OX   ", O),   # O fecha a diagonal secundária (casa 6)
])
def test_ia_vence_em_uma_jogada_quando_possivel(
    jogo: JogoDaVelha, classe: type[JogadorMinimax], casas: str, simbolo: str
) -> None:
    estado = Tabuleiro(casas)
    assert jogo.jogador_da_vez(estado) == simbolo
    jogada = classe(simbolo).escolher_jogada(jogo, estado)
    assert jogo.resultado(estado, jogada).vencedor() == simbolo


@pytest.mark.parametrize("classe", AGENTES_OTIMOS)
@pytest.mark.parametrize("casas, simbolo, bloqueio", [
    ("XX  O    ", O, 2),   # bloqueia linha
    ("XO  O   X", X, 7),   # bloqueia coluna do meio
    ("O X X    ", O, 6),   # bloqueia diagonal secundária
])
def test_ia_bloqueia_vitoria_imediata_do_adversario(
    jogo: JogoDaVelha, classe: type[JogadorMinimax], casas: str, simbolo: str,
    bloqueio: int
) -> None:
    estado = Tabuleiro(casas)
    assert jogo.jogador_da_vez(estado) == simbolo
    assert classe(simbolo).escolher_jogada(jogo, estado) == bloqueio


@pytest.mark.parametrize("casas", ESTADOS_DE_COMPARACAO)
def test_minimax_e_alfa_beta_dao_o_mesmo_valor_a_cada_jogada(
    jogo: JogoDaVelha, casas: str
) -> None:
    estado = Tabuleiro(casas)
    simbolo = jogo.jogador_da_vez(estado)
    valores_minimax = JogadorMinimax(simbolo).valores_das_jogadas(jogo, estado)
    valores_alfa_beta = JogadorAlfaBeta(simbolo).valores_das_jogadas(jogo, estado)
    assert valores_minimax == valores_alfa_beta


@pytest.mark.parametrize("casas", ESTADOS_DE_COMPARACAO)
def test_minimax_e_alfa_beta_escolhem_jogadas_de_mesmo_valor(
    jogo: JogoDaVelha, casas: str
) -> None:
    estado = Tabuleiro(casas)
    simbolo = jogo.jogador_da_vez(estado)
    minimax = JogadorMinimax(simbolo)
    valores = minimax.valores_das_jogadas(jogo, estado)
    jogada_minimax = minimax.escolher_jogada(jogo, estado)
    jogada_alfa_beta = JogadorAlfaBeta(simbolo).escolher_jogada(jogo, estado)
    assert valores[jogada_minimax] == valores[jogada_alfa_beta] == max(valores.values())


def test_minimax_expande_a_arvore_completa_a_partir_do_vazio(
    buscas_no_tabuleiro_vazio: tuple[JogadorMinimax, JogadorAlfaBeta, int, int]
) -> None:
    minimax, _, _, _ = buscas_no_tabuleiro_vazio
    assert minimax.contador.nos_expandidos == NOS_ARVORE_COMPLETA


def test_alfa_beta_expande_menos_nos_que_minimax_a_partir_do_vazio(
    buscas_no_tabuleiro_vazio: tuple[JogadorMinimax, JogadorAlfaBeta, int, int]
) -> None:
    minimax, alfa_beta, jogada_minimax, jogada_alfa_beta = buscas_no_tabuleiro_vazio
    assert alfa_beta.contador.nos_expandidos < minimax.contador.nos_expandidos
    assert jogada_minimax == jogada_alfa_beta


@pytest.mark.parametrize("casas", ESTADOS_DE_COMPARACAO)
def test_alfa_beta_nunca_expande_mais_nos_que_minimax(
    jogo: JogoDaVelha, casas: str
) -> None:
    estado = Tabuleiro(casas)
    simbolo = jogo.jogador_da_vez(estado)
    minimax, alfa_beta = JogadorMinimax(simbolo), JogadorAlfaBeta(simbolo)
    minimax.escolher_jogada(jogo, estado)
    alfa_beta.escolher_jogada(jogo, estado)
    assert alfa_beta.contador.nos_expandidos <= minimax.contador.nos_expandidos


def test_alfa_beta_contra_alfa_beta_empata(jogo: JogoDaVelha) -> None:
    resultado = Partida(jogo, JogadorAlfaBeta(X), JogadorAlfaBeta(O)).jogar()
    assert resultado.empate


def test_alfa_beta_contra_minimax_empata(jogo: JogoDaVelha) -> None:
    resultado = Partida(jogo, JogadorAlfaBeta(X), JogadorMinimax(O)).jogar()
    assert resultado.empate


@pytest.mark.parametrize("abertura", range(9))
def test_ias_perfeitas_empatam_com_qualquer_abertura(
    jogo: JogoDaVelha, abertura: int
) -> None:
    jogador_x = AberturaFixa(abertura, JogadorAlfaBeta(X))
    resultado = Partida(jogo, jogador_x, JogadorAlfaBeta(O)).jogar()
    assert resultado.empate


def test_alfa_beta_nunca_perde_para_o_aleatorio_em_200_partidas(
    jogo: JogoDaVelha
) -> None:
    gerador = random.Random(2026)
    derrotas = 0
    for numero in range(200):
        ia_joga_de_x = numero % 2 == 0
        ia = JogadorAlfaBeta(X if ia_joga_de_x else O)
        aleatorio = JogadorAleatorio(O if ia_joga_de_x else X, gerador)
        jogador_x, jogador_o = (ia, aleatorio) if ia_joga_de_x else (aleatorio, ia)
        resultado = Partida(jogo, jogador_x, jogador_o).jogar()
        derrotas += resultado.vencedor == aleatorio.simbolo
    assert derrotas == 0


def test_valor_da_posicao_inicial_e_empate(jogo: JogoDaVelha) -> None:
    valores = JogadorAlfaBeta(X).valores_das_jogadas(jogo, jogo.estado_inicial())
    assert max(valores.values()) == 0


def test_ia_prefere_vencer_agora_a_vencer_depois(jogo: JogoDaVelha) -> None:
    # X pode vencer já (casa 2) ou montar outra vitória; vencer já vale mais.
    estado = Tabuleiro("XX OO    ")
    valores = JogadorAlfaBeta(X).valores_das_jogadas(jogo, estado)
    assert valores[2] == max(valores.values()) == 1


def test_sem_jogadas_gera_erro(jogo: JogoDaVelha) -> None:
    with pytest.raises(ValueError):
        JogadorAlfaBeta(O).escolher_jogada(jogo, Tabuleiro("XXXOO    "))
