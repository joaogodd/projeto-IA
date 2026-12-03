# Jogo da Velha com Minimax e Poda Alfa-Beta

Projeto da disciplina de Inteligência Artificial: um agente que joga o Jogo da Velha de forma ótima usando **Busca Competitiva**.

> **Status:** em desenvolvimento (Entrega 1: definição e estrutura do projeto).

## Problema

Construir uma IA que nunca perde no Jogo da Velha (3x3): ela vence sempre que o adversário erra e empata contra um adversário perfeito. O jogo é determinístico, de dois jogadores, soma zero e com informação perfeita, o cenário clássico de jogos do capítulo 5 de Russell e Norvig.

## Tema

**Busca Competitiva e Jogos**, com três agentes:

- **Minimax**: explora a árvore de jogo inteira e escolhe a jogada de melhor valor garantido;
- **Alfa-Beta**: mesmo resultado do Minimax, mas poda ramos que não podem mudar a decisão (expande menos nós);
- **Minimax limitado**: corta a busca numa profundidade máxima e usa uma função heurística, para estudar onde uma IA não ótima falha (efeito horizonte).

O documento de definição, com justificativa e diagrama de classes, está em [`docs/definicao.pdf`](docs/definicao.pdf).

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

Saída atual (Hello World da estrutura):

```
Jogo da Velha com IA (Minimax e Alfa-Beta)

  |   |  
---------
  |   |  
---------
  |   |  
```

## Testes

```bash
pytest
```

## Documento de definição

O PDF e o diagrama são gerados por script (dependências separadas, não fazem parte do jogo):

```bash
pip install -r docs/requirements.txt
python docs/gerar_definicao.py
```

## Referência

RUSSELL, Stuart; NORVIG, Peter. **Inteligência Artificial: Uma Abordagem Moderna**. 4. ed. Rio de Janeiro: Elsevier. Capítulo 5 (Busca Competitiva), origem do pseudocódigo do Minimax e da poda Alfa-Beta.
