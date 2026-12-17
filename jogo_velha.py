import math
import random
from abc import ABC, abstractmethod

VAZIO = " "
LINHAS_VITORIA = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),
    (0, 3, 6), (1, 4, 7), (2, 5, 8),
    (0, 4, 8), (2, 4, 6),
]


class Tabuleiro:
    def __init__(self, casas: str = VAZIO * 9) -> None:
        self._casas = list(casas)

    def livres(self) -> list[int]:
        return [i for i in range(9) if self._casas[i] == VAZIO]

    def jogar(self, casa: int, simbolo: str) -> None:
        if casa not in self.livres():
            raise ValueError("Jogada inválida.")
        self._casas[casa] = simbolo

    def desfazer(self, casa: int) -> None:
        self._casas[casa] = VAZIO

    def vencedor(self) -> str | None:
        for a, b, c in LINHAS_VITORIA:
            if self._casas[a] != VAZIO and self._casas[a] == self._casas[b] == self._casas[c]:
                return self._casas[a]
        return None

    def terminou(self) -> bool:
        return self.vencedor() is not None or not self.livres()

    def __str__(self) -> str:
        c = [str(i + 1) if casa == VAZIO else casa for i, casa in enumerate(self._casas)]
        return (f" {c[0]} | {c[1]} | {c[2]}\n---+---+---\n"
                f" {c[3]} | {c[4]} | {c[5]}\n---+---+---\n"
                f" {c[6]} | {c[7]} | {c[8]}")


class Jogador(ABC):
    nome = ""

    def __init__(self, simbolo: str) -> None:
        self.simbolo = simbolo
        self.adversario = "O" if simbolo == "X" else "X"

    @abstractmethod
    def escolher(self, tabuleiro: Tabuleiro) -> int: ...


class JogadorHumano(Jogador):
    nome = "Humano"

    def escolher(self, tabuleiro: Tabuleiro) -> int:
        while True:
            texto = input(f"Sua jogada ({self.simbolo}), casa de 1 a 9: ")
            if texto.isdecimal() and int(texto) - 1 in tabuleiro.livres():
                return int(texto) - 1
            print("Jogada inválida.")


class JogadorAleatorio(Jogador):
    nome = "Aleatório"

    def escolher(self, tabuleiro: Tabuleiro) -> int:
        return random.choice(tabuleiro.livres())


class JogadorMinimax(Jogador):
    nome = "Minimax"

    def __init__(self, simbolo: str) -> None:
        super().__init__(simbolo)
        self.nos = 0

    def pontuacao(self, tabuleiro: Tabuleiro, profundidade: int) -> int:
        vencedor = tabuleiro.vencedor()
        if vencedor == self.simbolo:
            return 10 - profundidade
        if vencedor == self.adversario:
            return profundidade - 10
        return 0

    def escolher(self, tabuleiro: Tabuleiro) -> int:
        melhor_valor, melhor_casa = -math.inf, None
        for casa in tabuleiro.livres():
            tabuleiro.jogar(casa, self.simbolo)
            valor = self.minimax(tabuleiro, 1, False)
            tabuleiro.desfazer(casa)
            if valor > melhor_valor:
                melhor_valor, melhor_casa = valor, casa
        return melhor_casa

    def minimax(self, tabuleiro: Tabuleiro, profundidade: int, maximizando: bool) -> int:
        self.nos += 1
        if tabuleiro.terminou():
            return self.pontuacao(tabuleiro, profundidade)
        if maximizando:
            melhor = -math.inf
            for casa in tabuleiro.livres():
                tabuleiro.jogar(casa, self.simbolo)
                melhor = max(melhor, self.minimax(tabuleiro, profundidade + 1, False))
                tabuleiro.desfazer(casa)
            return melhor
        pior = math.inf
        for casa in tabuleiro.livres():
            tabuleiro.jogar(casa, self.adversario)
            pior = min(pior, self.minimax(tabuleiro, profundidade + 1, True))
            tabuleiro.desfazer(casa)
        return pior


class JogadorAlfaBeta(JogadorMinimax):
    nome = "Alfa-Beta"

    def escolher(self, tabuleiro: Tabuleiro) -> int:
        alfa, melhor_casa = -math.inf, None
        for casa in tabuleiro.livres():
            tabuleiro.jogar(casa, self.simbolo)
            valor = self.alfa_beta(tabuleiro, 1, False, alfa, math.inf)
            tabuleiro.desfazer(casa)
            if valor > alfa:
                alfa, melhor_casa = valor, casa
        return melhor_casa

    def alfa_beta(self, tabuleiro: Tabuleiro, profundidade: int, maximizando: bool,
                  alfa: float, beta: float) -> int:
        self.nos += 1
        if tabuleiro.terminou():
            return self.pontuacao(tabuleiro, profundidade)
        if maximizando:
            melhor = -math.inf
            for casa in tabuleiro.livres():
                tabuleiro.jogar(casa, self.simbolo)
                melhor = max(melhor, self.alfa_beta(tabuleiro, profundidade + 1, False, alfa, beta))
                tabuleiro.desfazer(casa)
                if melhor >= beta:
                    return melhor
                alfa = max(alfa, melhor)
            return melhor
        pior = math.inf
        for casa in tabuleiro.livres():
            tabuleiro.jogar(casa, self.adversario)
            pior = min(pior, self.alfa_beta(tabuleiro, profundidade + 1, True, alfa, beta))
            tabuleiro.desfazer(casa)
            if pior <= alfa:
                return pior
            beta = min(beta, pior)
        return pior


def jogar_partida(jogador_x: Jogador, jogador_o: Jogador, mostrar: bool = False) -> str | None:
    tabuleiro = Tabuleiro()
    jogador, proximo = jogador_x, jogador_o
    while not tabuleiro.terminou():
        casa = jogador.escolher(tabuleiro)
        tabuleiro.jogar(casa, jogador.simbolo)
        if mostrar:
            print(f"\n{jogador.nome} ({jogador.simbolo}) jogou na casa {casa + 1}:\n{tabuleiro}")
            if isinstance(jogador, JogadorMinimax):
                print(f"(analisou {jogador.nos} tabuleiros)")
                jogador.nos = 0
        jogador, proximo = proximo, jogador
    return tabuleiro.vencedor()


JOGADORES = {"1": JogadorHumano, "2": JogadorAleatorio, "3": JogadorMinimax, "4": JogadorAlfaBeta}


def escolher_jogador(simbolo: str) -> Jogador:
    print(f"\nQuem joga com {simbolo}?")
    for opcao, classe in JOGADORES.items():
        print(f"{opcao}. {classe.nome}")
    opcao = input("Escolha: ")
    while opcao not in JOGADORES:
        opcao = input("Opção inválida. Escolha: ")
    return JOGADORES[opcao](simbolo)


def main() -> None:
    print("Jogo da Velha com IA")
    jogador_x = escolher_jogador("X")
    jogador_o = escolher_jogador("O")
    print(f"\n{Tabuleiro()}")
    vencedor = jogar_partida(jogador_x, jogador_o, mostrar=True)
    print(f"\n{vencedor} venceu!" if vencedor else "\nEmpate!")


if __name__ == "__main__":
    main()
