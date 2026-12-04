"""Ponto de entrada do Jogo da Velha com IA: menu de modos de jogo."""

import sys
from collections.abc import Callable
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "src"))

from jogo_velha import (  # noqa: E402
    HeuristicaLinhasAbertas,
    Jogador,
    JogadorAlfaBeta,
    JogadorAleatorio,
    JogadorHumano,
    JogadorMinimax,
    JogadorMinimaxLimitado,
    JogoDaVelha,
    O,
    Partida,
    RegistroJogada,
    ResultadoPartida,
    X,
)

FabricaDeJogador = Callable[[str], Jogador]
FabricaDePartida = Callable[[], tuple[Jogador, Jogador]]


def ler_profundidade() -> int:
    """Pergunta a profundidade máxima da busca limitada (1 a 9)."""
    while True:
        texto = input("Profundidade máxima da busca (1 a 9): ").strip()
        if texto.isdigit() and 1 <= int(texto) <= 9:
            return int(texto)
        print("Digite um número de 1 a 9.")


def criar_limitado(simbolo: str) -> Jogador:
    return JogadorMinimaxLimitado(simbolo, ler_profundidade(), HeuristicaLinhasAbertas())


def humano_contra(fabrica_oponente: FabricaDeJogador) -> FabricaDePartida:
    """Monta uma partida do humano contra o oponente, com o humano escolhendo o símbolo."""
    def criar() -> tuple[Jogador, Jogador]:
        resposta = input("Você quer ser X (começa) ou O? [X/o]: ").strip().upper()
        if resposta == O:
            return fabrica_oponente(X), JogadorHumano(O)
        return JogadorHumano(X), fabrica_oponente(O)
    return criar


def maquinas(fabrica_x: FabricaDeJogador, fabrica_o: FabricaDeJogador) -> FabricaDePartida:
    return lambda: (fabrica_x(X), fabrica_o(O))


MODOS: dict[str, tuple[str, FabricaDePartida]] = {
    "1": ("Humano x Alfa-Beta (IA perfeita)", humano_contra(JogadorAlfaBeta)),
    "2": ("Humano x Minimax (sem poda, mais lento)", humano_contra(JogadorMinimax)),
    "3": ("Humano x Minimax limitado (heurística)", humano_contra(criar_limitado)),
    "4": ("Humano x Aleatório", humano_contra(JogadorAleatorio)),
    "5": ("Alfa-Beta x Alfa-Beta", maquinas(JogadorAlfaBeta, JogadorAlfaBeta)),
    "6": ("Aleatório x Alfa-Beta", maquinas(JogadorAleatorio, JogadorAlfaBeta)),
    "7": ("Minimax limitado x Alfa-Beta", maquinas(criar_limitado, JogadorAlfaBeta)),
}


def mostrar_jogada(jogador: Jogador, registro: RegistroJogada) -> None:
    print(f"\n{jogador.nome} jogou na casa {registro.casa + 1}:")
    print(registro.estado)
    if isinstance(jogador, JogadorMinimax):
        print(f"(busca expandiu {jogador.contador.nos_expandidos:,} nós)".replace(",", "."))
        jogador.contador.zerar()


def anunciar_resultado(resultado: ResultadoPartida, jogador_x: Jogador,
                       jogador_o: Jogador) -> None:
    if resultado.empate:
        print("\nEmpate!")
        return
    vencedor = jogador_x if resultado.vencedor == X else jogador_o
    print(f"\n{vencedor.nome} venceu!")


def escolher_modo() -> FabricaDePartida | None:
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
