import marimo

__generated_with = "0.18.0"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo
    return (mo,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Lista de Exercícios 3 - Modelos Contínuos
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Dependências
    """)
    return


@app.cell
def _():
    from scipy.stats import norm, expon, geom, binom
    return binom, expon, geom, norm


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Exercícios
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    1 - Uma f´abrica de carros sabe que os motores de sua fabrica¸c˜ao
    tˆem dura¸c˜ao normal com m´edia de 150.000 km e desvio padr˜ao de
    5.000 km. Qual a probabilidade de que um carro, escolhido ao
    acaso, dos fabricados por essa firma, tenha um motor que dure:

    a) menos de 170.000 km?

    b) entre 140.000 km e 165.000 km?

    c) Se a f´abrica substitui o motor que apresenta dura¸c˜ao inferior `a
    garantia, qual deve ser esta garantia para que a porcentagem de
    motores substitu´ıdos seja inferior a 0,2%?
    """)
    return


@app.cell
def _(norm):
    ### a)
    _mi = 150_000
    _sigma = 5_000
    _x = 170_000

    print(f"{norm.cdf(_x, loc=_mi, scale=_sigma):.4f}")
    return


@app.cell
def _(norm):
    ### b)
    _mi = 150_000
    _sigma = 5_000

    _p_final = (
       norm.cdf(165_000, loc=_mi, scale=_sigma)
        - norm.cdf(140_000, loc=_mi, scale=_sigma)
    )

    print(_p_final)
    return


@app.cell
def _(norm):
    ### c)
    _mi = 150_000
    _sigma = 5_000
    _p = 0.002

    print(norm.ppf(_p, loc=_mi, scale=_sigma))
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    2 - Uma f´abrica de tubos de TV determinou que a vida m´edia dos
    tubos de sua fabrica¸c˜ao ´e de 800 horas de uso cont´ınuo e segue
    uma distribui¸c˜ao exponencial. Qual a probabilidade de que a
    f´abrica tenha de substituir um tubo gratuitamente, se oferece uma
    garantia de 300 horas de uso? Seja X: vida ´util dos tubos de TV.
    """)
    return


@app.cell
def _(expon):
    _mi = 800
    _x = 300

    _lambda = 1/_mi

    print(expon.cdf(_x, scale=1/_lambda))
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    4 - A quantidade de ´oleo contida em cada lata fabricada por uma
    ind´ustria tem peso distribu´ıdo normalmente, com m´edia de 990 g e
    desvio padr˜ao de 10 g. Uma lata ´e rejeitada no com´ercio se tiver
    peso menor que 976 g.

    a) Se observarmos uma sequˆencia casual destas latas em uma linha
    de produ¸c˜ao, qual a probabilidade de que a 10a lata observada seja
    a 1a rejeitada?

    b) Nas condi¸c˜oes do item a, qual a probabilidade de que, em 20
    latas observadas, 3 sejam rejeitadas?
    """)
    return


@app.cell
def _(geom, norm):
    ### a)
    _mi = 990
    _sigma = 10
    _x_rejeitada = 976

    _p_rejeitada = norm.cdf(_x_rejeitada, loc=_mi, scale=_sigma)
    print("Probabilidade de uma rejeitada:", _p_rejeitada)

    _k = 10
    print("Probabilidade de 1a rejeitada na 10a tentativa:",
        geom.pmf(_k, _p_rejeitada)
         )
    return


@app.cell
def _(binom, norm):
    ### a)
    _mi = 990
    _sigma = 10
    _x_rejeitada = 976

    _p_rejeitada = norm.cdf(_x_rejeitada, loc=_mi, scale=_sigma)
    print("Probabilidade de uma rejeitada:", _p_rejeitada)

    _k = 3
    _n = 20
    print("Probabilidade de 3 rejeitadas em 20 tentativas:",
        binom.pmf(_k, _n, _p_rejeitada)
         )
    return


if __name__ == "__main__":
    app.run()
