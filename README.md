# Jogo da Velha com Minimax e Poda Alfa-Beta

Projeto da disciplina de Inteligência Artificial: um agente que joga o Jogo da Velha de forma ótima usando **Busca Competitiva**.

> **Status:** em desenvolvimento (Entrega 3: Minimax, Alfa-Beta e Minimax limitado com heurística funcionando; experimentos e relatório final na Entrega 4).

| Entrega | Conteúdo | Situação |
|---|---|---|
| 1 | Definição, diagrama de classes e estrutura | concluída |
| 2 | Tabuleiro, regras (interface do livro), jogadores humano e aleatório, partida | concluída |
| 3 | Minimax, Alfa-Beta e Minimax limitado com heurística | concluída |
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
| `JogadorMinimax`, `JogadorAlfaBeta`, `JogadorMinimaxLimitado` | `jogadores.py` | agentes de busca competitiva |
| `Heuristica` (abstrata) e `HeuristicaLinhasAbertas` | `heuristica.py` | função de avaliação para a busca limitada |
| `ContadorNos` | `contador.py` | conta estados expandidos para comparar os algoritmos |
| `Partida` | `partida.py` | alterna os jogadores por polimorfismo e registra o histórico |

## Como a IA decide

O núcleo fica em [`src/jogo_velha/jogadores.py`](src/jogo_velha/jogadores.py) e segue o pseudocódigo do cap. 5 do livro:

- **`JogadorMinimax._minimax`**: percorre a árvore até os estados terminais. Nos turnos da IA (MAX) fica com o maior valor dos filhos; nos turnos do adversário (MIN), com o menor.
- **`JogadorAlfaBeta._alfa_beta`**: mesma conta, mas guarda `alfa` (o melhor valor que MAX já tem garantido) e `beta` (o melhor que MIN já tem garantido). Quando um ramo não pode mais mudar a decisão (`valor >= beta` num nó MAX ou `valor <= alfa` num nó MIN), o resto dele é podado. A jogada escolhida é a mesma do Minimax.
- **`JogadorMinimaxLimitado`**: herda o Alfa-Beta e muda só dois métodos: o teste de corte (para também na profundidade máxima) e a avaliação (usa a `HeuristicaLinhasAbertas` nos estados não terminais). É o H-MINIMAX do livro.
- A utilidade (+1, -1, 0) é dividida pela profundidade em que o jogo acaba: assim a IA prefere vencer na hora a vencer depois e adia ao máximo uma derrota, sem mudar a ordem vitória > empate > derrota.

Primeira jogada a partir do tabuleiro vazio (mesma escolha, casa 1, valor 0 = empate com jogo perfeito):

| Algoritmo | Nós expandidos | Tempo aproximado |
|---|---|---|
| Minimax | 549.945 (a árvore completa do jogo) | 2 s |
| Alfa-Beta | 20.865 (cerca de 3,8%) | 0,1 s |

Os experimentos completos (vários estados, 200 partidas contra o aleatório, versão limitada contra a completa) entram na Entrega 4.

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

O menu oferece partidas humano x IA (Alfa-Beta, Minimax, Minimax limitado ou aleatório) e IA x IA. As casas são numeradas de 1 a 9 e, depois de cada jogada de uma IA, aparece quantos nós a busca expandiu. Exemplo de uma partida em que o humano erra e a IA aproveita:

```
=== Jogo da Velha com IA ===
1. Humano x Alfa-Beta (IA perfeita)
2. Humano x Minimax (sem poda, mais lento)
3. Humano x Minimax limitado (heurística)
4. Humano x Aleatório
5. Alfa-Beta x Alfa-Beta
6. Aleatório x Alfa-Beta
7. Minimax limitado x Alfa-Beta
0. Sair
Escolha: 1
Você quer ser X (começa) ou O? [X/o]: x
...
Alfa-Beta (O) jogou na casa 3:
X | X | O
---------
  | O |  
---------
  |   |  
(busca expandiu 74 nós)
...
Humano (X) jogou na casa 6:
X | X | O
---------
  | O | X
---------
  |   |  

Alfa-Beta (O) jogou na casa 7:
X | X | O
---------
  | O | X
---------
O |   |  
(busca expandiu 21 nós)

Alfa-Beta (O) venceu!
```

## Testes

```bash
pytest
```

Os testes cobrem: jogadas válidas, erro ao jogar em casa ocupada ou fora do tabuleiro, vitória em todas as linhas, colunas e diagonais, empate, alternância de jogadores, utilidade (+1, -1, 0), entrada do jogador humano e 200 partidas aleatório x aleatório que sempre terminam.

Testes do núcleo ([`tests/test_busca.py`](tests/test_busca.py)): a IA vence em 1 jogada quando pode e bloqueia a vitória imediata do adversário; Minimax e Alfa-Beta dão o mesmo valor a cada jogada; o Minimax expande exatamente os 549.945 nós da árvore e o Alfa-Beta expande menos; IA x IA termina sempre em empate (com qualquer abertura); o Alfa-Beta nunca perde para o aleatório em 200 partidas (semente fixa). A heurística e a versão limitada têm testes próprios. A suíte completa leva cerca de 20 segundos.

## Documento de definição

O PDF e o diagrama são gerados por script (dependências separadas, não fazem parte do jogo):

```bash
pip install -r docs/requirements.txt
python docs/gerar_definicao.py
```

## Referência

RUSSELL, Stuart; NORVIG, Peter. **Inteligência Artificial: Uma Abordagem Moderna**. 4. ed. Rio de Janeiro: Elsevier. Capítulo 5 (Busca Competitiva), origem do pseudocódigo do Minimax e da poda Alfa-Beta.
