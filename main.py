"""Ponto de entrada do Jogo da Velha com IA."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "src"))

from jogo_velha import Tabuleiro  # noqa: E402


def main() -> None:
    """Mostra o tabuleiro vazio (Hello World da estrutura)."""
    print("Jogo da Velha com IA (Minimax e Alfa-Beta)\n")
    print(Tabuleiro())


if __name__ == "__main__":
    main()
