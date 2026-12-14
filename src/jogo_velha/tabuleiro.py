VAZIO = " "
X = "X"
O = "O"

LINHAS_VENCEDORAS = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),
    (0, 3, 6), (1, 4, 7), (2, 5, 8),
    (0, 4, 8), (2, 4, 6),
]


class Tabuleiro:
    def __init__(self, casas: str = VAZIO * 9) -> None:
        self._casas = list(casas)

    @property
    def casas(self) -> str:
        return "".join(self._casas)

    def jogadas_validas(self) -> list[int]:
        return [i for i in range(9) if self._casas[i] == VAZIO]

    def aplicar(self, casa: int, simbolo: str) -> None:
        if casa not in self.jogadas_validas():
            raise ValueError("Jogada inválida.")
        self._casas[casa] = simbolo

    def vencedor(self) -> str | None:
        for a, b, c in LINHAS_VENCEDORAS:
            if self._casas[a] != VAZIO and self._casas[a] == self._casas[b] == self._casas[c]:
                return self._casas[a]
        return None

    def cheio(self) -> bool:
        return VAZIO not in self._casas

    def copia(self) -> "Tabuleiro":
        return Tabuleiro(self.casas)

    def __str__(self) -> str:
        textos = [str(i + 1) if casa == VAZIO else casa for i, casa in enumerate(self._casas)]
        linhas = [" | ".join(textos[i:i + 3]) for i in (0, 3, 6)]
        return "\n---------\n".join(linhas)
