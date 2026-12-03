"""Ponto de entrada do Jogo da Velha com IA: menu de modos de jogo."""

import sys
from collections.abc import Callable
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "src"))

from jogo_velha import (  # noqa: E402
    Jogador,
    JogadorAleatorio,
    JogadorHumano,
    JogoDaVelha,
    O,
    Partida,
    RegistroJogada,
    ResultadoPartida,
    X,
)

FabricaDeJogadores = Callable[[], tuple[Jogador, Jogador]]


def humano_contra_aleatorio() -> tuple[Jogador, Jogador]:
    """Pergunta com qual símbolo o humano quer jogar (X sempre começa)."""
    resposta = input("Você quer ser X (começa) ou O? [X/o]: ").strip().upper()
    if resposta == O:
        return JogadorAleatorio(X), JogadorHumano(O)
    return JogadorHumano(X), JogadorAleatorio(O)


def aleatorio_contra_aleatorio() -> tuple[Jogador, Jogador]:
    return JogadorAleatorio(X), JogadorAleatorio(O)


MODOS: dict[str, tuple[str, FabricaDeJogadores]] = {
    "1": ("Humano x Aleatório", humano_contra_aleatorio),
    "2": ("Aleatório x Aleatório (demonstração)", aleatorio_contra_aleatorio),
}


def mostrar_jogada(jogador: Jogador, registro: RegistroJogada) -> None:
    print(f"\n{jogador.nome} jogou na casa {registro.casa + 1}:")
    print(registro.estado)


def anunciar_resultado(resultado: ResultadoPartida, jogador_x: Jogador,
                       jogador_o: Jogador) -> None:
    if resultado.empate:
        print("\nEmpate!")
        return
    vencedor = jogador_x if resultado.vencedor == X else jogador_o
    print(f"\n{vencedor.nome} venceu!")


def escolher_modo() -> FabricaDeJogadores | None:
    """Mostra o menu e devolve a fábrica do modo escolhido (None para sair)."""
    print("\n=== Jogo da Velha com IA ===")
    for chave, (descricao, _) in MODOS.items():
        print(f"{chave}. {descricao}")
    print("0. Sair")
    while True:
        opcao = input("Escolha: ").strip()
        if opcao == "0":
            return None
        if opcao in MODOS:
            return MODOS[opcao][1]
        print("Opção inválida.")


def main() -> None:
    try:
        while (fabrica := escolher_modo()) is not None:
            jogador_x, jogador_o = fabrica()
            print(f"\n{jogador_x.nome} contra {jogador_o.nome}")
            resultado = Partida(JogoDaVelha(), jogador_x, jogador_o, mostrar_jogada).jogar()
            anunciar_resultado(resultado, jogador_x, jogador_o)
    except (KeyboardInterrupt, EOFError):
        print()
    print("Até a próxima!")


if __name__ == "__main__":
    main()
