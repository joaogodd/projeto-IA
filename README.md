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
python main.py
```

O programa pergunta quem joga com X e quem joga com O: humano, aleatório, Minimax, Alfa-Beta ou Minimax limitado. Qualquer combinação funciona, e X sempre começa. As casas livres aparecem numeradas de 1 a 9.

Exemplo de jogada da IA:

```
Alfa-Beta (O) jogou na casa 7:
X | X | O
---------
4 | O | X
---------
O | 8 | 9
(busca expandiu 21 nós)

O venceu!
```

## Testes

```bash
pytest
```

São 17 testes (60 casos) e levam cerca de 10 segundos.

## Algoritmos

- **Minimax:** percorre a árvore de jogadas até o fim. Na vez da IA, fica com o maior valor; na vez do adversário, com o menor.
- **Alfa-Beta:** escolhe a mesma jogada do Minimax, mas ignora os ramos que não podem mudar a decisão. `alfa` é o melhor valor já garantido para a IA e `beta`, o melhor já garantido para o adversário.
- **Minimax limitado:** é o Alfa-Beta com profundidade máxima. Onde a busca para antes do fim do jogo, uma heurística estima o valor: linhas abertas para a IA menos linhas abertas para o adversário.

Vitória vale +1, derrota -1 e empate 0. O valor é dividido pela profundidade, para a IA preferir a vitória mais rápida.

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

Com o tabuleiro vazio, o Minimax levou 1,4 s e o Alfa-Beta, 0,05 s. A poda economiza mais quando há mais jogadas pela frente.

### Contra o jogador aleatório

200 partidas para cada IA, 100 jogando de X e 100 jogando de O.

| IA | Vitórias | Empates | Derrotas |
|---|---|---|---|
| Minimax | 185 | 15 | 0 |
| Alfa-Beta | 185 | 15 | 0 |
| Limitado, profundidade 1 | 160 | 16 | 24 |
| Limitado, profundidade 2 | 182 | 14 | 4 |
| Limitado, profundidade 3 | 184 | 14 | 2 |

Minimax e Alfa-Beta, que olham até o fim do jogo, nunca perderam.

### Minimax limitado contra Alfa-Beta

| Profundidade | Limitado de X | Limitado de O |
|---|---|---|
| 1, 2 e 3 | empate | empate |
| 4 e 5 | empate | derrota |

O Alfa-Beta completo nunca perdeu, e o IA contra IA empata em qualquer abertura.

### Onde o Minimax limitado falha

**Profundidade 1 não bloqueia.** A busca para logo depois da jogada da própria IA, então ela não vê a resposta do adversário. Na partida abaixo, X tinha 7 e 8 e a IA (O) jogou na casa 1 em vez de bloquear a 9:

```
O | 2 | 3
---------
4 | O | 6
---------
X | X | X
```

**Profundidade 2 e 3 caem em garfo.** O garfo é uma jogada que cria duas ameaças ao mesmo tempo. Partida com profundidade 2, casas jogadas 8 5 1 3 7 2 4: a IA (O) jogou na 3 para ameaçar a diagonal 3-5-7. X bloqueou na 7 e esse bloqueio criou duas ameaças (4 e 9). A derrota só aparece 4 jogadas depois da decisão errada, além do que a IA enxerga. Com profundidade 3 o erro é o mesmo (casas 2 5 6 7 3 1 9).

```
X | O | O
---------
X | O | 6
---------
X | X | 9
```

**Mais profundidade não garante jogar melhor.** Com profundidade 4 e 5, a IA perde para o Alfa-Beta (casas 1 3 4 7 5 2 6), e com 3 não perdia. Depois de X abrir no canto 1, a única resposta segura de O é o centro. A IA escolheu o canto 3, porque a heurística avaliou bem o estado em que a busca parou. A derrota acontece 6 jogadas depois, além do horizonte. Com profundidade 3 ela escolheu o centro, mas por sorte da heurística, não porque viu o perigo. Este é o efeito horizonte descrito no cap. 5 do livro.

```
X | O | O
---------
X | X | X
---------
O | 8 | 9
```

## Limitações

- O Minimax puro só é viável porque o jogo é pequeno. Num jogo maior, como o xadrez, a árvore completa não caberia no tempo disponível.
- A heurística de linhas abertas é fraca: não percebe ameaças imediatas nem garfos. Por isso a versão limitada perde.
- As jogadas são testadas sempre na mesma ordem (casa 1 a 9). Uma ordem melhor, por exemplo o centro primeiro, tende a fazer o Alfa-Beta podar mais.
- A busca não guarda estados já calculados. O mesmo tabuleiro, alcançado por caminhos diferentes, é calculado de novo.
- O jogo só tem interface de texto.

## Código

| Arquivo em `src/jogo_velha/` | Conteúdo |
|---|---|
| `tabuleiro.py` | tabuleiro e validação das jogadas |
| `jogo.py` | regras do jogo |
| `jogadores.py` | humano, aleatório e as três IAs |
| `heuristica.py` | heurística do Minimax limitado |
| `contador.py` | contagem de nós expandidos |
| `partida.py` | andamento da partida |

O problema, a justificativa e o diagrama de classes estão em [docs/definicao.pdf](docs/definicao.pdf).

## Referência

RUSSELL, Stuart; NORVIG, Peter. Inteligência Artificial: Uma Abordagem Moderna. 4. ed. Rio de Janeiro: Elsevier. Capítulo 5, de onde vem o pseudocódigo do Minimax e do Alfa-Beta.
