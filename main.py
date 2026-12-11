import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "src"))

from jogo_velha.heuristica import HeuristicaLinhasAbertas
from jogo_velha.jogadores import (
    Jogador,
    JogadorAlfaBeta,
    JogadorAleatorio,
    JogadorHumano,
    JogadorMinimax,
    JogadorMinimaxLimitado,
)
from jogo_velha.jogo import JogoDaVelha
from jogo_velha.partida import Partida
from jogo_velha.tabuleiro import O, Tabuleiro, X

JOGADORES = {
    "1": JogadorHumano,
    "2": JogadorAleatorio,
    "3": JogadorMinimax,
    "4": JogadorAlfaBeta,
    "5": JogadorMinimaxLimitado,
}


def perguntar(mensagem: str, opcoes: list[str]) -> str:
    resposta = input(mensagem)
    while resposta not in opcoes:
        resposta = input("Opção inválida. " + mensagem)
    return resposta


def escolher_jogador(simbolo: str) -> Jogador:
    print(f"\nQuem joga com {simbolo}?")
    for opcao, classe in JOGADORES.items():
        print(f"{opcao}. {classe.nome}")
    classe = JOGADORES[perguntar("Escolha: ", list(JOGADORES))]
    if classe is JogadorMinimaxLimitado:
        profundidade = int(perguntar("Profundidade (1 a 9): ", list("123456789")))
        return classe(simbolo, profundidade, HeuristicaLinhasAbertas())
    return classe(simbolo)


def mostrar_jogada(jogador: Jogador, casa: int, estado: Tabuleiro) -> None:
    print(f"\n{jogador.nome} ({jogador.simbolo}) jogou na casa {casa + 1}:\n{estado}")
    if isinstance(jogador, JogadorMinimax):
        print(f"(busca expandiu {jogador.contador.nos_expandidos} nós)")
        jogador.contador.zerar()


def main() -> None:
    print("Jogo da Velha com IA")
    jogador_x, jogador_o = escolher_jogador(X), escolher_jogador(O)
    print(f"\n{Tabuleiro()}")
    vencedor = Partida(JogoDaVelha(), jogador_x, jogador_o, mostrar_jogada).jogar()
    print(f"\n{vencedor} venceu!" if vencedor else "\nEmpate!")


if __name__ == "__main__":
    main()
