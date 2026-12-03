"""Gera o diagrama de classes (PNG) e o documento de definição (PDF) do projeto.

Uso: python docs/gerar_definicao.py
Requer as bibliotecas de docs/requirements.txt (matplotlib e fpdf2).
"""

from dataclasses import dataclass, field
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from fpdf import FPDF  # noqa: E402
from matplotlib.patches import Rectangle  # noqa: E402

PASTA_DOCS = Path(__file__).parent
ARQUIVO_DIAGRAMA = PASTA_DOCS / "diagrama_classes.png"
ARQUIVO_PDF = PASTA_DOCS / "definicao.pdf"
FONTE_TTF = Path("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")
FONTE_TTF_NEGRITO = Path("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf")

ALTURA_LINHA = 2.6
LARGURA_CARACTERE = 0.95
MARGEM_CAIXA = 1.2
COR_ABSTRATA = "#e8eef7"
COR_CONCRETA = "#ffffff"
COR_NUCLEO = "#fdf1dc"


@dataclass
class CaixaClasse:
    """Uma classe no diagrama UML: nome, atributos, métodos e posição."""

    nome: str
    x: float
    y: float
    atributos: list[str] = field(default_factory=list)
    metodos: list[str] = field(default_factory=list)
    abstrata: bool = False
    nucleo: bool = False

    @property
    def largura(self) -> float:
        textos = [self.nome, *self.atributos, *self.metodos]
        return max(len(texto) for texto in textos) * LARGURA_CARACTERE + 2 * MARGEM_CAIXA

    @property
    def altura(self) -> float:
        linhas_cabecalho = 2 if self.abstrata else 1
        linhas = linhas_cabecalho + max(len(self.atributos), 1) + max(len(self.metodos), 1)
        return linhas * ALTURA_LINHA + 4 * MARGEM_CAIXA

    @property
    def topo(self) -> tuple[float, float]:
        return (self.x + self.largura / 2, self.y + self.altura)

    @property
    def base(self) -> tuple[float, float]:
        return (self.x + self.largura / 2, self.y)

    @property
    def esquerda(self) -> tuple[float, float]:
        return (self.x, self.y + self.altura / 2)

    @property
    def direita(self) -> tuple[float, float]:
        return (self.x + self.largura, self.y + self.altura / 2)


def definir_classes() -> dict[str, CaixaClasse]:
    """Descreve as classes planejadas e onde cada uma fica no desenho."""
    classes = [
        CaixaClasse("Partida", 44, 84, ["- jogadores", "- historico"],
                    ["+ jogar(): resultado"]),
        CaixaClasse("Jogo", 2, 54, [],
                    ["+ jogador_da_vez(estado)", "+ acoes(estado)",
                     "+ resultado(estado, acao)", "+ terminal(estado)",
                     "+ utilidade(estado, jogador)"], abstrata=True),
        CaixaClasse("JogoDaVelha", 5, 36, [], ["(implementa a interface Jogo)"]),
        CaixaClasse("Tabuleiro", 2, 2, ["- _casas: list[str]"],
                    ["+ jogadas_validas()", "+ aplicar(casa, simbolo)",
                     "+ vencedor()", "+ cheio()", "+ copia()"]),
        CaixaClasse("Jogador", 62, 60, ["- simbolo"],
                    ["+ escolher_jogada(jogo, estado)"], abstrata=True),
        CaixaClasse("JogadorHumano", 36, 38, [], ["+ escolher_jogada(...)"]),
        CaixaClasse("JogadorAleatorio", 60, 38, [], ["+ escolher_jogada(...)"]),
        CaixaClasse("JogadorMinimax", 87, 38, ["- contador: ContadorNos"],
                    ["+ escolher_jogada(...)", "# _minimax(estado)"], nucleo=True),
        CaixaClasse("JogadorAlfaBeta", 87, 19, [],
                    ["# _alfa_beta(estado, alfa, beta)"], nucleo=True),
        CaixaClasse("JogadorMinimaxLimitado", 87, 0, ["- profundidade_max", "- heuristica"],
                    ["# _alfa_beta(..., profundidade)"]),
        CaixaClasse("ContadorNos", 122, 52, ["- nos_expandidos: int"],
                    ["+ incrementar()", "+ zerar()"]),
        CaixaClasse("Heuristica", 124, 22, [], ["+ avaliar(estado, jogador)"],
                    abstrata=True),
        CaixaClasse("HeuristicaLinhasAbertas", 122, 4, [], ["+ avaliar(...)"]),
    ]
    return {classe.nome: classe for classe in classes}


def desenhar_caixa(eixo: plt.Axes, classe: CaixaClasse) -> None:
    """Desenha a caixa UML com três compartimentos."""
    cor = COR_NUCLEO if classe.nucleo else COR_ABSTRATA if classe.abstrata else COR_CONCRETA
    eixo.add_patch(Rectangle((classe.x, classe.y), classe.largura, classe.altura,
                             facecolor=cor, edgecolor="black", linewidth=1.2))
    cursor_y = classe.y + classe.altura - MARGEM_CAIXA - ALTURA_LINHA / 2
    centro_x = classe.x + classe.largura / 2
    if classe.abstrata:
        eixo.text(centro_x, cursor_y, "«abstrata»", ha="center", va="center", fontsize=7)
        cursor_y -= ALTURA_LINHA
    eixo.text(centro_x, cursor_y, classe.nome, ha="center", va="center", fontsize=9,
              fontweight="bold", fontstyle="italic" if classe.abstrata else "normal")
    cursor_y = desenhar_compartimento(eixo, classe, cursor_y, classe.atributos)
    desenhar_compartimento(eixo, classe, cursor_y, classe.metodos)


def desenhar_compartimento(eixo: plt.Axes, classe: CaixaClasse, cursor_y: float,
                           linhas: list[str]) -> float:
    """Desenha a divisória e o texto de um compartimento; devolve o centro da última linha."""
    divisoria_y = cursor_y - ALTURA_LINHA / 2 - MARGEM_CAIXA / 2
    eixo.plot([classe.x, classe.x + classe.largura], [divisoria_y] * 2,
              color="black", linewidth=0.8)
    cursor_y = divisoria_y - MARGEM_CAIXA / 2 - ALTURA_LINHA / 2
    for linha in linhas:
        eixo.text(classe.x + MARGEM_CAIXA, cursor_y, linha, va="center", fontsize=7.5,
                  family="monospace")
        cursor_y -= ALTURA_LINHA
    return cursor_y + ALTURA_LINHA if linhas else cursor_y


def ligar_heranca(eixo: plt.Axes, filha: CaixaClasse, mae: CaixaClasse) -> None:
    """Seta de herança (triângulo vazado apontando para a classe mãe)."""
    eixo.annotate("", xy=mae.base, xytext=filha.topo,
                  arrowprops=dict(arrowstyle="-|>,head_width=0.5,head_length=1.0",
                                  facecolor="white", edgecolor="black", linewidth=1.0))


def ligar_associacao(eixo: plt.Axes, origem: tuple[float, float],
                     destino: tuple[float, float], rotulo: str, tracejada: bool = False) -> None:
    """Seta simples de associação ou dependência, com rótulo no meio."""
    eixo.annotate("", xy=destino, xytext=origem,
                  arrowprops=dict(arrowstyle="->", color="#444444", linewidth=1.0,
                                  linestyle="--" if tracejada else "-"))
    meio_x = (origem[0] + destino[0]) / 2
    meio_y = (origem[1] + destino[1]) / 2
    eixo.text(meio_x, meio_y + 1, rotulo, ha="center", fontsize=7, color="#444444",
              bbox=dict(facecolor="white", edgecolor="none", pad=0.5))


def gerar_diagrama() -> None:
    """Desenha todas as classes e relações e salva o PNG."""
    classes = definir_classes()
    figura, eixo = plt.subplots(figsize=(16, 9.5))
    eixo.set_xlim(0, 160)
    eixo.set_ylim(-2, 100)
    eixo.axis("off")

    for classe in classes.values():
        desenhar_caixa(eixo, classe)

    for filha, mae in [("JogoDaVelha", "Jogo"), ("JogadorHumano", "Jogador"),
                       ("JogadorAleatorio", "Jogador"), ("JogadorMinimax", "Jogador"),
                       ("JogadorAlfaBeta", "JogadorMinimax"),
                       ("JogadorMinimaxLimitado", "JogadorAlfaBeta"),
                       ("HeuristicaLinhasAbertas", "Heuristica")]:
        ligar_heranca(eixo, classes[filha], classes[mae])

    partida = classes["Partida"]
    ligar_associacao(eixo, partida.esquerda, classes["Jogo"].topo, "usa")
    ligar_associacao(eixo, partida.direita, classes["Jogador"].topo, "2 jogadores")
    ligar_associacao(eixo, classes["JogoDaVelha"].base, classes["Tabuleiro"].topo,
                     "estado", tracejada=True)
    ligar_associacao(eixo, classes["JogadorMinimax"].direita,
                     classes["ContadorNos"].esquerda, "conta nós")
    ligar_associacao(eixo, classes["JogadorMinimaxLimitado"].direita,
                     classes["Heuristica"].esquerda, "avalia")

    eixo.set_title("Jogo da Velha com IA: diagrama de classes (UML simplificado)",
                   fontsize=13, fontweight="bold")
    figura.tight_layout()
    figura.savefig(ARQUIVO_DIAGRAMA, dpi=170)
    plt.close(figura)


class DocumentoDefinicao(FPDF):
    """PDF da Entrega 1 com o texto de definição e o diagrama."""

    def __init__(self) -> None:
        super().__init__(orientation="P", unit="mm", format="A4")
        self.add_font("DejaVu", "", str(FONTE_TTF))
        self.add_font("DejaVu", "B", str(FONTE_TTF_NEGRITO))
        self.set_margins(20, 18, 20)
        self.set_auto_page_break(auto=True, margin=16)

    def titulo_secao(self, texto: str) -> None:
        self.ln(2)
        self.set_font("DejaVu", "B", 12)
        self.cell(0, 7, texto, new_x="LMARGIN", new_y="NEXT")

    def paragrafo(self, texto: str) -> None:
        self.set_font("DejaVu", "", 10)
        self.multi_cell(0, 5.2, texto, new_x="LMARGIN", new_y="NEXT")
        self.ln(1)

    def topicos(self, itens: list[str]) -> None:
        self.set_font("DejaVu", "", 10)
        for item in itens:
            self.multi_cell(0, 5.2, f"•  {item}", new_x="LMARGIN", new_y="NEXT", align="L")
        self.ln(1)


def escrever_texto(pdf: DocumentoDefinicao) -> None:
    """Primeira página: problema, tema, justificativa e plano."""
    pdf.add_page()
    pdf.set_font("DejaVu", "B", 16)
    pdf.cell(0, 9, "Jogo da Velha com Minimax e Poda Alfa-Beta",
             new_x="LMARGIN", new_y="NEXT", align="C")
    pdf.set_font("DejaVu", "", 10)
    pdf.cell(0, 6, "Projeto da disciplina de Inteligência Artificial: Documento de Definição "
             "(Entrega 1)", new_x="LMARGIN", new_y="NEXT", align="C")
    pdf.ln(3)

    pdf.titulo_secao("1. Problema")
    pdf.paragrafo(
        "Construir um agente capaz de jogar o Jogo da Velha (3x3) de forma ótima, ou seja, "
        "que nunca perde: vence sempre que o adversário erra e empata contra um adversário "
        "perfeito. O jogo é determinístico, de dois jogadores, soma zero e com informação "
        "perfeita, exatamente o cenário de jogos estudado no capítulo 5 do livro.")

    pdf.titulo_secao("2. Tema escolhido")
    pdf.paragrafo("Busca Competitiva e Jogos: algoritmo Minimax e sua otimização com poda "
                  "Alfa-Beta (Russell e Norvig, cap. 5).")

    pdf.titulo_secao("3. Justificativa")
    pdf.topicos([
        "O espaço de estados é pequeno (menos de 9! = 362.880 sequências de jogadas), então a "
        "busca completa roda em segundos e permite verificar que a IA é de fato ótima.",
        "Com o mesmo problema dá para comparar Minimax puro e Alfa-Beta de forma objetiva: "
        "ambos escolhem jogadas de mesmo valor, mas o Alfa-Beta expande bem menos nós.",
        "Uma versão com profundidade limitada e função heurística mostra as limitações reais "
        "da busca (efeito horizonte, heurística fraca), o que alimenta a seção de falhas do "
        "relatório final.",
        "As regras são simples, então o esforço vai para a corretude do algoritmo e para a "
        "qualidade do código, que é o foco da avaliação.",
    ])

    pdf.titulo_secao("4. Organização do código (POO)")
    pdf.topicos([
        "Jogo (classe abstrata) segue a interface formal do livro: jogador_da_vez, acoes, "
        "resultado, terminal e utilidade. JogoDaVelha implementa essa interface usando a "
        "classe Tabuleiro, que encapsula as casas.",
        "Jogador (classe abstrata) define escolher_jogada. As subclasses (humano, aleatório, "
        "Minimax, Alfa-Beta e Minimax limitado) são intercambiáveis por polimorfismo: a "
        "Partida não sabe qual tipo de jogador está usando.",
        "JogadorAlfaBeta herda de JogadorMinimax e sobrescreve apenas a busca; "
        "JogadorMinimaxLimitado herda do Alfa-Beta e acrescenta profundidade máxima e uma "
        "Heuristica (classe abstrata, com HeuristicaLinhasAbertas como implementação).",
        "ContadorNos registra os estados expandidos para comparar os algoritmos.",
    ])

    pdf.titulo_secao("5. Ferramentas e plano")
    pdf.paragrafo(
        "Python 3.10+, apenas biblioteca padrão no código do jogo, pytest para os testes de "
        "unidade e Git/GitHub para o versionamento. Entregas: (1) definição e estrutura; "
        "(2) tabuleiro, regras, jogadores humano e aleatório e partida; (3) Minimax, "
        "Alfa-Beta e versão limitada com heurística; (4) experimentos, resultados e "
        "polimento.")

    pdf.titulo_secao("Referência")
    pdf.paragrafo("RUSSELL, Stuart; NORVIG, Peter. Inteligência Artificial: Uma Abordagem "
                  "Moderna. 4. ed. Rio de Janeiro: Elsevier. Capítulo 5, Busca Competitiva.")


def escrever_diagrama(pdf: DocumentoDefinicao) -> None:
    """Segunda página: diagrama de classes em paisagem."""
    pdf.add_page(orientation="L")
    pdf.set_font("DejaVu", "B", 12)
    pdf.cell(0, 7, "6. Diagrama de classes (UML simplificado)", new_x="LMARGIN", new_y="NEXT")
    largura_imagem = pdf.w - 50
    pdf.image(str(ARQUIVO_DIAGRAMA), x=(pdf.w - largura_imagem) / 2, w=largura_imagem)
    pdf.set_font("DejaVu", "", 8.5)
    pdf.multi_cell(0, 4.5, "Legenda: azul, classe abstrata; laranja, núcleo do algoritmo "
                   "(Minimax e Alfa-Beta); seta com triângulo vazado, herança; seta simples, "
                   "associação; seta tracejada, dependência. Prefixos: + público, - privado, "
                   "# protegido.")


def gerar_pdf() -> None:
    """Monta o PDF completo."""
    pdf = DocumentoDefinicao()
    escrever_texto(pdf)
    escrever_diagrama(pdf)
    pdf.output(str(ARQUIVO_PDF))


if __name__ == "__main__":
    gerar_diagrama()
    gerar_pdf()
    print(f"Gerados: {ARQUIVO_DIAGRAMA.name} e {ARQUIVO_PDF.name}")
