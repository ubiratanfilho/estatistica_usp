import marimo

__generated_with = "0.18.0"
app = marimo.App(width="medium")


@app.cell
def _(mo):
    mo.md(r"""
    # Lista de Exercícios
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Dependências
    """)
    return


@app.cell
def _():
    import marimo as mo
    return (mo,)


@app.cell
def _(mo):
    mo.md(r"""
    ## Exercícios
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    1 - Um total de 28% dos homens americanos fuma cigarros, 7% fumam charutos e 5% fumam cigarros e charutos.
    Qual percentual de homens é não fumante?
    """)
    return


@app.cell
def _():
    p_cigarros = 0.28
    p_charutos = 0.07
    p_cigarros_charutos = 0.05

    p_nao_fumantes = 1 - (p_cigarros + p_charutos - p_cigarros_charutos)
    print(p_nao_fumantes)
    return


@app.cell
def _(mo):
    mo.md(r"""
    2 - (O erro de Cardano) Girolamo Cardano afirmava que se alguém lançar um dado três vezes, a probabilidade de sair
    um dado número (como um quatro) é igual a 50%. Esse resultado está correto?
    """)
    return


@app.cell
def _():
    x = "lancar um dado 3 vezes e sair apenas um numero"
    prob_falha_uma_vez = 5/6
    prob_falha_total = prob_falha_uma_vez ** 3  # Elevado a 3 tentativas
    p_x = 1 - prob_falha_total
    print(p_x) # -> 0.42129...
    return


@app.cell
def _(mo):
    mo.md(r"""
    3 - A teoria da confiabilidade estuda sistemas e seus componentes, como por exemplo sistemas mecânicos e eletrônicos (um automóvel ou um computador) e sistemas biológicos, como o corpo humano. O objetivo da teoria é estudar as relações entre o funcionamento dos componentes e do sistema. A Figura seguir ilustra um sistema composto de dois componentes ligados em série.
    """)
    return


@app.cell
def _(mo):
    mermaid_diagram = """
    flowchart LR
        %% Diagrama (a)
        subgraph A["(a)"]
            direction LR
            start1 --- n1((1)) --- n2((2)) --- end1
            style n1 fill:#fff,stroke:#333,stroke-width:2px
            style n2 fill:#fff,stroke:#333,stroke-width:2px
            style start1 opacity:0
            style end1 opacity:0
        end

        %% Diagrama (b)
        subgraph B["(b)"]
            direction LR
            start2 --- split
            split --- n1b((1)) --- join
            split --- n2b((2)) --- join
            join --- end2
            style n1b fill:#fff,stroke:#333,stroke-width:2px
            style n2b fill:#fff,stroke:#333,stroke-width:2px
            style start2 opacity:0
            style end2 opacity:0
            style split opacity:0
            style join opacity:0
        end
    """
    mo.mermaid(mermaid_diagram).center()
    return


@app.cell
def _(mo):
    mo.md(r"""
    No caso (a), o sistema da figura funcionará se os componentes 1 e 2 funcionarem simultaneamente:

    $P(F) = P(A\_1 \\cap A\_2) = P(A\_1)P(A\_2) = p\_1p\_2$

    Essa é a confiabilidade do sistema.
    Se os componentes 1 e 2 estiverem em paralelo, como na Figura (b), então o sistema funcionará se pelo menos um dos dois componentes funcionar. Ou seja,

    $P(F) = P(A\_1 \\cup A\_2) = P(A\_1) + P(A\_2) - P(A\_1 \\cap A\_2) = p\_1 + p\_2 - p\_1p\_2..$

    Na figura a seguir temos um sistema com três componentes funcionando independentemente, com confiabilidades p1, p2 e p3. Obtenha a confiabilidade do sistema.
    """)
    return


@app.cell
def _(mo):
    mermaid_diagram_2 = """
    flowchart LR
        start --- n1((1))
        n1 --- split
        split --- n2((2))
        split --- n3((3))
        n2 --- join
        n3 --- join
        join --- finish

        style n1 fill:#fff,stroke:#333,stroke-width:2px
        style n2 fill:#fff,stroke:#333,stroke-width:2px
        style n3 fill:#fff,stroke:#333,stroke-width:2px
        style start opacity:0
        style finish opacity:0
        style split opacity:0
        style join opacity:0
    """
    mo.mermaid(mermaid_diagram_2).center()
    return


@app.cell
def _(mo):
    mo.md(r"""
    P(F) = P(A1 inter A23)

    P(A23) = P(A2 U A3) = P(A2) + P(A3) - P(A2 inter A3) = p2 + p3 - p2p3

    P(F) = p1 * (p2 + p3 - p2p3)
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    4 - A urna A contém 3 fichas vermelhas e 2 azuis, e a urna B contém 2 vermelhas e 8 azuis. Joga-se uma moeda
    “honesta”. Se a moeda der cara, extrai-se uma ficha da urna A; se der coroa, extrai-se uma ficha da urna B. Uma ficha
    vermelha é extraída. Qual a probabilidade de ter saído cara no lançamento?
    """)
    return


@app.cell
def _():
    h = "saiu cara no lancamento"
    e = "ficha vermelha foi extraida"

    p_eh = 3/5
    p_h = 1/2
    p_ehl = 2/10
    p_hl = 1/2

    p_he = (p_eh*p_h)/(p_eh*p_h + p_ehl*p_hl)
    print(p_he)
    return


@app.cell
def _(mo):
    mo.md(r"""
    5 - Uma caixa tem 3 moedas: uma não viciada, outra com 2 caras e uma terceira viciada, de modo que a probabilidade
    de ocorrer cara nesta moeda é de 1/5. Uma moeda é selecionada ao acaso na caixa. Saiu cara. Qual a probabilidade de
    que a 3a moeda tenha sido a selecionada?
    """)
    return


@app.cell
def _():
    _h = "terceira moeda foi selecionada"
    _e = "saiu cara"

    _p_eh = 1/5
    _p_h = 1/3
    _p_ehl = 3/4
    _p_hl = 2/3

    _p_he = (_p_eh*_p_h)/(_p_eh*_p_h + _p_ehl*_p_hl)

    print(_p_he)
    return


@app.cell
def _(mo):
    mo.md(r"""
    6 - Um aluno responde a um teste de múltipla escolha com 4 alternativas com uma só correta. A probabilidade de
    que ele saiba a resposta certa de uma questão é de 30%. Se ele não sabe a resposta, existe a possibilidade de acertar “no
    chute”. Não existe a possibilidade de ele obter a resposta certa por “cola”. Se ele acertou a questão, qual a probabilidade
    de ele realmente saber a resposta?
    """)
    return


app._unparsable_cell(
    r"""
    _h = \"sabe a resposta\"
    _e = \"acertou a questao\"

    _p_eh = 1
    _p_h = 0.3
    _p_ehl = 
    _p_hl = 

    _p_he = (_p_eh*_p_h)/(_p_eh*_p_h + _p_ehl*_p_hl)

    print(_p_he)
    """,
    name="_"
)


if __name__ == "__main__":
    app.run()
