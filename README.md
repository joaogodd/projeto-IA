# Jogo da Velha com Minimax e Poda Alfa-Beta

Projeto da disciplina de Inteligência Artificial. Tema: Busca Competitiva e Jogos.

Uma IA que joga Jogo da Velha (3x3) e nunca perde: vence quando o adversário erra e empata quando ele joga perfeitamente.

## Instalação

Requer Python 3.10 ou superior.

```bash
git clone https://github.com/joaogodd/projeto-IA.git
cd projeto-IA
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

No Windows, ative o ambiente com `.venv\Scripts\activate`.

## Execução

```bash
python jogo_velha.py
```

O programa pergunta quem joga com X e quem joga com O: humano, aleatório, Minimax ou Alfa-Beta. Qualquer combinação funciona, e X sempre começa. As casas livres aparecem numeradas de 1 a 9.

Exemplo de jogada da IA:

```
Alfa-Beta (O) jogou na casa 7:
 X | X | O
---+---+---
 4 | O | X
---+---+---
 O | 8 | 9
(analisou 21 tabuleiros)

O venceu!
```

## Testes

```bash
pytest
```

São 14 testes (52 casos), todos em `test_jogo_velha.py`, e levam cerca de 10 segundos.

## Algoritmos

- **Minimax:** percorre a árvore de jogadas até o fim. Na vez da IA, fica com o maior valor; na vez do adversário, com o menor.
- **Alfa-Beta:** escolhe a mesma jogada do Minimax, mas ignora os ramos que não podem mudar a decisão. `alfa` é o melhor valor já garantido para a IA e `beta`, o melhor já garantido para o adversário.

A busca testa cada jogada no próprio tabuleiro e desfaz depois. Pontuação de um final de jogo: vitória vale `10 - profundidade`, derrota `profundidade - 10` e empate 0. Assim a IA prefere vencer rápido e, se for perder, perder o mais tarde possível.

## Resultados

Os números abaixo saem de `python experimentos/rodar_experimentos.py`, que leva cerca de 3 minutos. Os relatórios completos ficam em [experimentos/resultados/](experimentos/resultados/). Nas sequências de jogadas, X joga primeiro e as jogadas se alternam.

### Minimax x Alfa-Beta

Nós expandidos para escolher uma jogada. Os dois escolheram a mesma jogada em todos os estados.

| Estado (`.` = vazio) | Minimax | Alfa-Beta | Redução |
|---|---|---|---|
| `.........` | 549.945 | 20.865 | 96,2% |
| `X........` | 59.704 | 2.787 | 95,3% |
| `X...O....` | 7.331 | 870 | 88,1% |
| `XO..X....` | 1.060 | 409 | 61,4% |
| `XOX.O....` | 205 | 109 | 46,8% |

Com o tabuleiro vazio, o Minimax levou 1,2 s e o Alfa-Beta, 0,04 s. A poda economiza mais quando há mais jogadas pela frente.

### Contra o jogador aleatório

200 partidas para cada IA, 100 jogando de X e 100 jogando de O.

| IA | Vitórias | Empates | Derrotas |
|---|---|---|---|
| Minimax | 185 | 15 | 0 |
| Alfa-Beta | 185 | 15 | 0 |

Minimax e Alfa-Beta, que olham até o fim do jogo, nunca perderam. Jogando IA contra IA, o resultado é sempre empate, qualquer que seja a abertura.

### Onde o sistema falha

**Não aproveita os erros do adversário.** Contra o aleatório, que joga sem pensar, ainda houve 15 empates em 200 partidas. O Minimax supõe que o adversário sempre joga a melhor resposta. Por isso todas as jogadas que só garantem empate valem 0 para ele, e ele fica com a primeira da lista (casa 1 a 9), mesmo que outra desse ao adversário mais chances de errar. É uma consequência da teoria: o Minimax maximiza o resultado garantido, não o resultado esperado contra um adversário que erra.

**O Minimax puro é caro.** Para escolher a primeira jogada, ele visita 549.945 estados, que são a árvore inteira do jogo. O Alfa-Beta chega à mesma jogada com 20.865. Num tabuleiro maior, o Minimax puro não terminaria em tempo útil.

**A poda rende menos no fim da partida.** Com o tabuleiro vazio, o Alfa-Beta economiza 96,2% dos nós; com 4 casas ocupadas, só 46,8%. Com poucas jogadas sobrando, a árvore é pequena e quase não há ramos para cortar.

## Limitações

- O Minimax puro só é viável porque o jogo é pequeno. Num jogo maior, como o xadrez, a árvore completa não caberia no tempo disponível.
- As jogadas são testadas sempre na mesma ordem (casa 1 a 9). Uma ordem melhor, por exemplo o centro primeiro, tende a fazer o Alfa-Beta podar mais.
- A busca não guarda estados já calculados. O mesmo tabuleiro, alcançado por caminhos diferentes, é calculado de novo.
- O jogo só tem interface de texto.

## Código

Todo o jogo está em `jogo_velha.py`:

| Parte | Conteúdo |
|---|---|
| `Tabuleiro` | as 9 casas, jogar, desfazer e achar o vencedor |
| `Jogador` | classe abstrata com o método `escolher` |
| `JogadorHumano`, `JogadorAleatorio` | jogadores sem inteligência |
| `JogadorMinimax` | busca completa |
| `JogadorAlfaBeta` | busca com poda, filho do Minimax |
| `jogar_partida` e `main` | andamento da partida e menu |

O problema, a justificativa e o diagrama de classes estão em [docs/definicao.pdf](docs/definicao.pdf).

## Referência

RUSSELL, Stuart; NORVIG, Peter. Inteligência Artificial: Uma Abordagem Moderna. 4. ed. Rio de Janeiro: Elsevier. Capítulo 5, de onde vem o pseudocódigo do Minimax e do Alfa-Beta.
