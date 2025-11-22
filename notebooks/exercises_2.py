import marimo

__generated_with = "0.18.0"
app = marimo.App(width="medium")


@app.cell
def _(mo):
    mo.md(r"""
    # Exercícios 2 - Modelos Discretos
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
    from math import factorial, exp, comb
    return comb, exp, factorial, mo


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Métodos
    """)
    return


@app.cell
def _(comb, exp, factorial):
    def binomial_distribution(
        n: int,
        k: int,
        p: float,
    ) -> float:
        return factorial(n)/(factorial(n-k)*factorial(k)) * p**k * (1-p)**(n-k)


    def poisson_distribution(
        l: float,
        k: int
    ) -> float:
        return (exp(-l)*l**k)/factorial(k)

    def hipergeometric_distribution(
        N: int,
        N1: int,
        n: int,
        k: int
    ):
        return comb(N1, k)*comb(N-N1, n-k)/comb(N, n)
    return (
        binomial_distribution,
        hipergeometric_distribution,
        poisson_distribution,
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Exercícios
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    1 - Uma urna tem 20 bolas pretas e 30 brancas. Retiram-se 25
    bolas com reposição. Qual a probabilidade de que:

    a) 2 sejam pretas?

    b) pelo menos 3 sejam pretas?
    """)
    return


@app.cell
def _(binomial_distribution):
    ### a)
    # distribuição binomial
    _n = 25
    _k = 2
    _p = 20/(30+20)

    print("a:", binomial_distribution(_n, _k, _p))
    return


@app.cell
def _(binomial_distribution):
    ### b)
    # distribuição binomial
    _n = 25
    _k = 2
    _p = 20/(30+20)

    _p_final = (
        1 
        - (
            binomial_distribution(_n, 0, _p)
            + binomial_distribution(_n, 1, _p)
            + binomial_distribution(_n, 2, _p)
        )
    )

    print("b:", _p_final)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    2 - A probabilidade de um arqueiro acertar um alvo com uma ´unica
    flecha ´e de 0,20. Lan¸ca 30 flechas no alvo. Qual a probabilidade
    de que:

    a) exatamente 4 acertem o alvo?

    b) pelo menos 3 acertem o alvo?
    """)
    return


@app.cell
def _(binomial_distribution):
    ### a)
    # distribuição binomial
    _n = 30
    _k = 4
    _p = 0.20

    print("a:", binomial_distribution(_n, _k, _p))
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    3 - Ao escrever sua tese de doutorado, um aluno cometeu diversos
    erros tipogr´aficos. Ele verificou que, em m´edia, h´a λ = 0, 5 erros
    por p´agina, ou seja, um erro a cada duas p´aginas. Assumindo que
    a distribui¸c˜ao dos erros segue o modelo de Poisson, calcule a
    probabilidade de que h´a, pelo menos, um erro em uma p´agina
    qualquer dessa tese
    """)
    return


@app.cell
def _(poisson_distribution):
    _l = 0.5
    _k = 0

    print(1 - poisson_distribution(_l, _k))
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    4 - Numa estrada h´a 2 acidentes para cada 100 km. Qual a
    probabilidade de que em:

    a) 250 km ocorram pelo menos 3 acidentes?

    b) 300 km ocorram 5 acidentes?
    """)
    return


@app.cell
def _(poisson_distribution):
    ### a)
    _l = 2/100 * 250

    print(
        1
        - (
            poisson_distribution(_l, 0)
            + poisson_distribution(_l, 1)
            + poisson_distribution(_l, 2)
        )
    )
    return


@app.cell
def _(poisson_distribution):
    ### b)
    _l = 2/100 * 300
    _k = 5

    print(poisson_distribution(_l, _k))
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    5 - Numa urna h´a 40 bolas brancas e 60 pretas. Retiram-se 20
    bolas. Qual a probabilidade de que ocorram no m´ınimo 2 bolas
    brancas, considerando as extra¸c˜oes:

    a) sem reposi¸c˜ao;

    b) com reposi¸c˜ao.
    """)
    return


@app.cell
def _(hipergeometric_distribution):
    ### a)
    # distribuição hipergeometrica
    _N = 100
    _N1 = 40
    _n = 20

    _p_final = (
        1 
        - (
            hipergeometric_distribution(_N, _N1, _n, 0)
            + hipergeometric_distribution(_N, _N1, _n, 1)
        )
    )

    print("a:", _p_final)
    return


@app.cell
def _(binomial_distribution):
    ### b)
    # distribuição binomial
    _n = 20
    _p = 40/(40+60)

    _p_final = (
        1 
        - (
            binomial_distribution(_n, 0, _p)
            + binomial_distribution(_n, 1, _p)
        )
    )

    print("a:", _p_final)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    6 - Suponha que temos uma urna com 36 bolas, sendo 27 bolas
    brancas e 9 pretas. Bolas s˜ao retiradas at´e que uma bola preta
    apare¸ca. Qual ´e a probabilidade de que precisaremos de mais de
    seis retiradas para sortear a primeira bola preta?
    """)
    return


@app.cell
def _(hipergeometric_distribution):
    # distribuição hipergeometrica
    _N = 36
    _N1 = 9
    _n = 6
    _k = 6

    _p_final = hipergeometric_distribution(_N, _N1, _n, _k)

    print(_p_final)
    return


if __name__ == "__main__":
    app.run()
