# Jogo da Velha com Minimax e Poda Alfa-Beta

Projeto da disciplina de Inteligência Artificial: um agente que joga o Jogo da Velha de forma ótima usando **Busca Competitiva**.

> **Status:** em desenvolvimento (Entrega 2: regras do jogo, jogadores humano e aleatório e partida funcionando; a IA ainda não é inteligente).

| Entrega | Conteúdo | Situação |
|---|---|---|
| 1 | Definição, diagrama de classes e estrutura | concluída |
| 2 | Tabuleiro, regras (interface do livro), jogadores humano e aleatório, partida | concluída |
| 3 | Minimax, Alfa-Beta e Minimax limitado com heurística | a fazer |
| 4 | Experimentos, resultados e polimento | a fazer |

## Problema

Construir uma IA que nunca perde no Jogo da Velha (3x3): ela vence sempre que o adversário erra e empata contra um adversário perfeito. O jogo é determinístico, de dois jogadores, soma zero e com informação perfeita, o cenário clássico de jogos do capítulo 5 de Russell e Norvig.

## Tema

**Busca Competitiva e Jogos**, com três agentes:

- **Minimax**: explora a árvore de jogo inteira e escolhe a jogada de melhor valor garantido;
- **Alfa-Beta**: mesmo resultado do Minimax, mas poda ramos que não podem mudar a decisão (expande menos nós);
- **Minimax limitado**: corta a busca numa profundidade máxima e usa uma função heurística, para estudar onde uma IA não ótima falha (efeito horizonte).

O documento de definição, com justificativa e diagrama de classes, está em [`docs/definicao.pdf`](docs/definicao.pdf).

## Organização do código

| Classe | Arquivo | Papel |
|---|---|---|
| `Tabuleiro` | `tabuleiro.py` | casas encapsuladas, jogadas válidas, aplicar jogada, vencedor, cheio, cópia |
| `Jogo` (abstrata) e `JogoDaVelha` | `jogo.py` | interface formal do livro: `estado_inicial`, `jogador_da_vez`, `acoes`, `resultado`, `terminal`, `utilidade` |
| `Jogador` (abstrata) | `jogadores.py` | contrato `escolher_jogada(jogo, estado)` |
| `JogadorHumano`, `JogadorAleatorio` | `jogadores.py` | jogador pelo teclado e adversário sem inteligência |
| `JogadorMinimax`, `JogadorAlfaBeta`, `JogadorMinimaxLimitado` | `jogadores.py` | agentes de busca (esqueletos nesta entrega) |
| `Heuristica` (abstrata) | `heuristica.py` | função de avaliação para a busca limitada |
| `ContadorNos` | `contador.py` | conta estados expandidos para comparar os algoritmos |
| `Partida` | `partida.py` | alterna os jogadores por polimorfismo e registra o histórico |

## Estrutura do projeto

```
jogo-da-velha-ia/
  main.py                 # ponto de entrada
  src/jogo_velha/         # código do jogo e dos agentes (só biblioteca padrão)
  tests/                  # testes de unidade (pytest)
  experimentos/           # comparação entre algoritmos (entregas futuras)
  docs/                   # documento de definição e diagrama de classes
```

![Diagrama de classes](docs/diagrama_classes.png)

## Instalação

Requisitos: Python 3.10 ou superior.

```bash
git clone https://github.com/joaogodd/projeto-IA.git
cd projeto-IA
python3 -m venv .venv
source .venv/bin/activate        # no Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Execução

```bash
python main.py
```

O menu oferece **Humano x Aleatório** e **Aleatório x Aleatório**. As casas são numeradas de 1 a 9:

```
=== Jogo da Velha com IA ===
1. Humano x Aleatório
2. Aleatório x Aleatório (demonstração)
0. Sair
Escolha: 1
Você quer ser X (começa) ou O? [X/o]: x

Humano (X) contra Aleatório (O)
Casas livres:
1 | 2 | 3
---------
4 | 5 | 6
---------
7 | 8 | 9
Sua jogada (X), casa de 1 a 9: 5

Humano (X) jogou na casa 5:
  |   |  
---------
  | X |  
---------
  |   |  

Aleatório (O) jogou na casa 8:
  |   |  
---------
  | X |  
---------
  | O |  
...
Humano (X) venceu!
```

## Testes

```bash
pytest
```

Os testes cobrem: jogadas válidas, erro ao jogar em casa ocupada ou fora do tabuleiro, vitória em todas as linhas, colunas e diagonais, empate, alternância de jogadores, utilidade (+1, -1, 0), entrada do jogador humano e 200 partidas aleatório x aleatório que sempre terminam.

## Documento de definição

O PDF e o diagrama são gerados por script (dependências separadas, não fazem parte do jogo):

```bash
pip install -r docs/requirements.txt
python docs/gerar_definicao.py
```

## Referência

RUSSELL, Stuart; NORVIG, Peter. **Inteligência Artificial: Uma Abordagem Moderna**. 4. ed. Rio de Janeiro: Elsevier. Capítulo 5 (Busca Competitiva), origem do pseudocódigo do Minimax e da poda Alfa-Beta.
