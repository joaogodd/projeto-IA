"""Jogadores do Jogo da Velha: humano, aleatório e agentes de busca competitiva."""

import math
import random
from abc import ABC, abstractmethod
from collections.abc import Callable

from jogo_velha.contador import ContadorNos
from jogo_velha.heuristica import Heuristica
from jogo_velha.jogo import Jogo
from jogo_velha.tabuleiro import VAZIO, Tabuleiro, formatar_grade, validar_simbolo

JogoTabuleiro = Jogo[Tabuleiro, int]


class Jogador(ABC):
    """Participante da partida: recebe o estado e devolve a casa onde vai jogar."""

    DESCRICAO = "Jogador"

    def __init__(self, simbolo: str) -> None:
        validar_simbolo(simbolo)
        self._simbolo = simbolo

    @property
    def simbolo(self) -> str:
        return self._simbolo

    @property
    def nome(self) -> str:
        return f"{self.DESCRICAO} ({self._simbolo})"

    @abstractmethod
    def escolher_jogada(self, jogo: JogoTabuleiro, estado: Tabuleiro) -> int:
        """Casa (0 a 8) escolhida para o estado dado."""


class JogadorHumano(Jogador):
    """Lê a jogada do teclado (casas numeradas de 1 a 9 para facilitar)."""

    DESCRICAO = "Humano"

    def __init__(self, simbolo: str,
                 entrada: Callable[[str], str] = input,
                 saida: Callable[[str], None] = print) -> None:
        super().__init__(simbolo)
        self._entrada = entrada
        self._saida = saida

    def escolher_jogada(self, jogo: JogoTabuleiro, estado: Tabuleiro) -> int:
        acoes = jogo.acoes(estado)
        self._saida("Casas livres:\n" + self._grade_numerada(estado))
        while True:
            texto = self._entrada(f"Sua jogada ({self.simbolo}), casa de 1 a 9: ")
            casa = self._interpretar(texto)
            if casa in acoes:
                return casa
            self._saida("Jogada inválida: escolha o número de uma casa livre.")

    @staticmethod
    def _grade_numerada(estado: Tabuleiro) -> str:
        return formatar_grade(
            str(indice + 1) if casa == VAZIO else casa
            for indice, casa in enumerate(estado.casas)
        )

    @staticmethod
    def _interpretar(texto: str) -> int | None:
        try:
            return int(texto.strip()) - 1
        except ValueError:
            return None


class JogadorAleatorio(Jogador):
    """Escolhe uma casa livre ao acaso (adversário de referência sem inteligência)."""

    DESCRICAO = "Aleatório"

    def __init__(self, simbolo: str, gerador: random.Random | None = None) -> None:
        super().__init__(simbolo)
        self._gerador = gerador or random.Random()

    def escolher_jogada(self, jogo: JogoTabuleiro, estado: Tabuleiro) -> int:
        return self._gerador.choice(jogo.acoes(estado))


class JogadorMinimax(Jogador):
    """Agente que escolhe a jogada de maior valor minimax (Russell e Norvig, fig. 5.3).

    O valor é sempre calculado do ponto de vista deste jogador (MAX). As subclasses
    trocam a busca (_valor_do_filho) ou o teste de corte e a avaliação, sem mudar
    escolher_jogada.
    """

    DESCRICAO = "Minimax"

    def __init__(self, simbolo: str, contador: ContadorNos | None = None) -> None:
        super().__init__(simbolo)
        self._contador = contador or ContadorNos()

    @property
    def contador(self) -> ContadorNos:
        return self._contador

    def escolher_jogada(self, jogo: JogoTabuleiro, estado: Tabuleiro) -> int:
        """Avalia cada jogada possível e devolve a de maior valor (a primeira, se empatar)."""
        melhor_acao: int | None = None
        melhor_valor = -math.inf
        for acao in jogo.acoes(estado):
            valor = self._valor_do_filho(jogo, jogo.resultado(estado, acao), melhor_valor)
            if valor > melhor_valor:
                melhor_acao, melhor_valor = acao, valor
        if melhor_acao is None:
            raise ValueError("Não há jogadas possíveis: a partida já terminou.")
        return melhor_acao

    def valores_das_jogadas(self, jogo: JogoTabuleiro, estado: Tabuleiro) -> dict[int, float]:
        """Valor exato de cada jogada possível (útil para explicar a decisão)."""
        return {
            acao: self._valor_do_filho(jogo, jogo.resultado(estado, acao), -math.inf)
            for acao in jogo.acoes(estado)
        }

    def _valor_do_filho(self, jogo: JogoTabuleiro, filho: Tabuleiro,
                        melhor_valor: float) -> float:
        """Valor do estado após uma jogada da raiz (o Minimax não usa melhor_valor)."""
        return self._minimax(jogo, filho, profundidade=1)

    def _teste_de_corte(self, jogo: JogoTabuleiro, estado: Tabuleiro,
                        profundidade: int) -> bool:
        """Onde a busca para; no Minimax completo, só nos estados terminais."""
        return jogo.terminal(estado)

    def _avaliar(self, jogo: JogoTabuleiro, estado: Tabuleiro, profundidade: int) -> float:
        """Utilidade dividida pela profundidade: vitórias rápidas valem mais.

        Assim a IA prefere vencer já a vencer depois, e adia ao máximo uma
        derrota inevitável, sem mudar o sinal (vitória > empate > derrota).
        """
        return jogo.utilidade(estado, self.simbolo) / profundidade

    def _minimax(self, jogo: JogoTabuleiro, estado: Tabuleiro, profundidade: int) -> float:
        """Valor minimax do estado para este jogador.

        Algoritmo (cap. 5 do livro):
        1. Conta o nó no contador.
        2. Se _teste_de_corte for verdadeiro, devolve _avaliar(estado).
        3. Se for a vez deste jogador (MAX), devolve o MAIOR valor entre os filhos;
           se for a vez do adversário (MIN), devolve o MENOR.
           Cada filho é avaliado recursivamente com profundidade + 1.
        """
        self._contador.incrementar()
        if self._teste_de_corte(jogo, estado, profundidade):
            return self._avaliar(jogo, estado, profundidade)
        valores = [
            self._minimax(jogo, jogo.resultado(estado, acao), profundidade + 1)
            for acao in jogo.acoes(estado)
        ]
        return max(valores) if self._vez_de_max(jogo, estado) else min(valores)

    def _vez_de_max(self, jogo: JogoTabuleiro, estado: Tabuleiro) -> bool:
        """True se quem joga no estado é este agente (MAX)."""
        return jogo.jogador_da_vez(estado) == self.simbolo


class JogadorAlfaBeta(JogadorMinimax):
    """Minimax com poda alfa-beta (Russell e Norvig, fig. 5.7): mesma escolha, menos nós."""

    DESCRICAO = "Alfa-Beta"

    def _valor_do_filho(self, jogo: JogoTabuleiro, filho: Tabuleiro,
                        melhor_valor: float) -> float:
        """A melhor jogada já achada na raiz vira o alfa inicial do filho."""
        return self._alfa_beta(jogo, filho, melhor_valor, math.inf, profundidade=1)

    def _alfa_beta(self, jogo: JogoTabuleiro, estado: Tabuleiro,
                   alfa: float, beta: float, profundidade: int) -> float:
        """Valor minimax do estado, podando ramos que não mudam a decisão.

        alfa: melhor valor já garantido para MAX no caminho até aqui.
        beta: melhor valor já garantido para MIN no caminho até aqui.
        Algoritmo:
        1. Conta o nó; se _teste_de_corte, devolve _avaliar(estado).
        2. Nó MAX: percorre os filhos guardando o maior valor v e atualizando
           alfa = max(alfa, v); se v >= beta, para (MIN nunca deixaria chegar aqui).
        3. Nó MIN: simétrico, guarda o menor v, atualiza beta = min(beta, v) e
           para se v <= alfa.
        """
        self._contador.incrementar()
        if self._teste_de_corte(jogo, estado, profundidade):
            return self._avaliar(jogo, estado, profundidade)
        if self._vez_de_max(jogo, estado):
            return self._valor_max(jogo, estado, alfa, beta, profundidade)
        return self._valor_min(jogo, estado, alfa, beta, profundidade)

    def _valor_max(self, jogo: JogoTabuleiro, estado: Tabuleiro,
                   alfa: float, beta: float, profundidade: int) -> float:
        """Nó MAX: maior valor entre os filhos, com corte beta."""
        valor = -math.inf
        for acao in jogo.acoes(estado):
            filho = jogo.resultado(estado, acao)
            valor = max(valor, self._alfa_beta(jogo, filho, alfa, beta, profundidade + 1))
            if valor >= beta:
                return valor
            alfa = max(alfa, valor)
        return valor

    def _valor_min(self, jogo: JogoTabuleiro, estado: Tabuleiro,
                   alfa: float, beta: float, profundidade: int) -> float:
        """Nó MIN: menor valor entre os filhos, com corte alfa."""
        valor = math.inf
        for acao in jogo.acoes(estado):
            filho = jogo.resultado(estado, acao)
            valor = min(valor, self._alfa_beta(jogo, filho, alfa, beta, profundidade + 1))
            if valor <= alfa:
                return valor
            beta = min(beta, valor)
        return valor


class JogadorMinimaxLimitado(JogadorAlfaBeta):
    """Alfa-Beta que para numa profundidade máxima e estima o valor com uma heurística.

    Corresponde ao H-MINIMAX do livro: TERMINAL vira teste de corte e UTILIDADE vira
    a função de avaliação nos estados não terminais.
    """

    DESCRICAO = "Minimax limitado"

    def __init__(self, simbolo: str, profundidade_max: int, heuristica: Heuristica,
                 contador: ContadorNos | None = None) -> None:
        if profundidade_max < 1:
            raise ValueError("A profundidade máxima precisa ser pelo menos 1.")
        super().__init__(simbolo, contador)
        self._profundidade_max = profundidade_max
        self._heuristica = heuristica

    @property
    def nome(self) -> str:
        return f"{self.DESCRICAO} p={self._profundidade_max} ({self.simbolo})"

    def _teste_de_corte(self, jogo: JogoTabuleiro, estado: Tabuleiro,
                        profundidade: int) -> bool:
        return jogo.terminal(estado) or profundidade >= self._profundidade_max

    def _avaliar(self, jogo: JogoTabuleiro, estado: Tabuleiro, profundidade: int) -> float:
        if jogo.terminal(estado):
            return super()._avaliar(jogo, estado, profundidade)
        return self._heuristica.avaliar(estado, self.simbolo) / profundidade
