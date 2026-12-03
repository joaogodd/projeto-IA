"""Representação do tabuleiro 3x3 do Jogo da Velha."""

from collections.abc import Iterable

VAZIO = " "
X = "X"
O = "O"
SIMBOLOS_JOGADORES = (X, O)
TAMANHO = 3
TOTAL_CASAS = TAMANHO * TAMANHO

LINHAS_VENCEDORAS: tuple[tuple[int, int, int], ...] = (
    (0, 1, 2), (3, 4, 5), (6, 7, 8),  # linhas
    (0, 3, 6), (1, 4, 7), (2, 5, 8),  # colunas
    (0, 4, 8), (2, 4, 6),             # diagonais
)


class JogadaInvalidaError(ValueError):
    """Jogada fora do tabuleiro, em casa ocupada ou com símbolo inválido."""


def adversario(simbolo: str) -> str:
    """Devolve o símbolo do outro jogador."""
    validar_simbolo(simbolo)
    return O if simbolo == X else X


def validar_simbolo(simbolo: str) -> None:
    """Garante que o símbolo é X ou O."""
    if simbolo not in SIMBOLOS_JOGADORES:
        raise JogadaInvalidaError(f"Símbolo inválido: {simbolo!r} (use X ou O).")


class Tabuleiro:
    """Guarda as nove casas do jogo, numeradas de 0 a 8 (linha a linha).

    As casas ficam encapsuladas: só mudam por meio de aplicar(), que valida a jogada.
    """

    def __init__(self, casas: Iterable[str] | None = None) -> None:
        self._casas: list[str] = [VAZIO] * TOTAL_CASAS if casas is None else list(casas)
        self._validar_casas()

    def _validar_casas(self) -> None:
        if len(self._casas) != TOTAL_CASAS:
            raise ValueError(f"O tabuleiro precisa de {TOTAL_CASAS} casas.")
        invalidas = set(self._casas) - {VAZIO, X, O}
        if invalidas:
            raise ValueError(f"Conteúdo de casa inválido: {sorted(invalidas)}.")

    @property
    def casas(self) -> tuple[str, ...]:
        """Cópia somente leitura das casas."""
        return tuple(self._casas)

    def jogadas_validas(self) -> list[int]:
        """Índices das casas vazias."""
        return [indice for indice, casa in enumerate(self._casas) if casa == VAZIO]

    def aplicar(self, casa: int, simbolo: str) -> None:
        """Marca a casa com o símbolo; levanta JogadaInvalidaError se não puder."""
        validar_simbolo(simbolo)
        if not 0 <= casa < TOTAL_CASAS:
            raise JogadaInvalidaError(f"Casa {casa} fora do tabuleiro (use 0 a 8).")
        if self._casas[casa] != VAZIO:
            raise JogadaInvalidaError(f"Casa {casa} já está ocupada.")
        self._casas[casa] = simbolo

    def vencedor(self) -> str | None:
        """Símbolo de quem completou uma linha, coluna ou diagonal; None se ninguém."""
        for a, b, c in LINHAS_VENCEDORAS:
            if self._casas[a] != VAZIO and self._casas[a] == self._casas[b] == self._casas[c]:
                return self._casas[a]
        return None

    def cheio(self) -> bool:
        """True se não há casa vazia."""
        return VAZIO not in self._casas

    def quantidade(self, simbolo: str) -> int:
        """Quantas casas têm o símbolo dado."""
        return self._casas.count(simbolo)

    def copia(self) -> "Tabuleiro":
        """Novo tabuleiro independente com as mesmas casas."""
        return Tabuleiro(self._casas)

    def __eq__(self, outro: object) -> bool:
        return isinstance(outro, Tabuleiro) and self._casas == outro._casas

    def __repr__(self) -> str:
        return f"Tabuleiro({''.join(self._casas)!r})"

    def __str__(self) -> str:
        return formatar_grade(self._casas)


def formatar_grade(conteudos: Iterable[str]) -> str:
    """Desenha nove textos como uma grade 3x3."""
    lista = list(conteudos)
    linhas = [" | ".join(lista[inicio:inicio + TAMANHO])
              for inicio in range(0, TOTAL_CASAS, TAMANHO)]
    separador = "\n" + "-" * (TAMANHO * 4 - 3) + "\n"
    return separador.join(linhas)
