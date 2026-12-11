# Jogo da Velha com Minimax e Poda Alfa-Beta

Projeto da disciplina de Inteligência Artificial. Tema: Busca Competitiva e Jogos.

Uma IA que joga Jogo da Velha (3x3) e nunca perde: vence quando o adversário erra e empata quando ele joga perfeitamente.

Status: entregas 1, 2 e 3 concluídas. Falta a 4 (experimentos e relatório final).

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

São 88 testes e levam cerca de 15 segundos.

## Algoritmos

- **Minimax:** percorre a árvore de jogadas até o fim. Na vez da IA, fica com o maior valor; na vez do adversário, com o menor.
- **Alfa-Beta:** escolhe a mesma jogada do Minimax, mas ignora os ramos que não podem mudar a decisão. `alfa` é o melhor valor já garantido para a IA e `beta`, o melhor já garantido para o adversário.
- **Minimax limitado:** é o Alfa-Beta com profundidade máxima. Onde a busca para antes do fim do jogo, uma heurística estima o valor: linhas abertas para a IA menos linhas abertas para o adversário.

Vitória vale +1, derrota -1 e empate 0. O valor é dividido pela profundidade, para a IA preferir a vitória mais rápida.

## Resultados

Primeira jogada, com o tabuleiro vazio:

| Algoritmo | Nós expandidos | Tempo aproximado |
|---|---|---|
| Minimax | 549.945 | 2 s |
| Alfa-Beta | 20.865 | 0,1 s |

- IA contra IA (Alfa-Beta): empate em todas as 9 aberturas possíveis.
- Alfa-Beta contra jogador aleatório: nenhuma derrota em 200 partidas.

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
