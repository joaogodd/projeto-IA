"""Representação do tabuleiro 3x3 do Jogo da Velha."""

VAZIO = " "
TAMANHO = 3


class Tabuleiro:
    """Guarda as nove casas do jogo, numeradas de 0 a 8 (linha a linha)."""

    def __init__(self) -> None:
        self._casas: list[str] = [VAZIO] * (TAMANHO * TAMANHO)

    def __str__(self) -> str:
        linhas = [
            " | ".join(self._casas[inicio:inicio + TAMANHO])
            for inicio in range(0, TAMANHO * TAMANHO, TAMANHO)
        ]
        separador = "\n" + "-" * (TAMANHO * 4 - 3) + "\n"
        return separador.join(linhas)
