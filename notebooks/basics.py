import marimo

__generated_with = "0.23.4"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo
    import matplotlib.pyplot as plt
    import seaborn as sns
    import polars as pl
    import random

    return mo, pl, plt, random, sns


@app.cell
def _(random):
    def random_char() -> str:
        return chr(random.randint(ord('a'), ord('z')))

    def random_str(n:int=10):
        return ''.join([random_char() for _ in range(n)])

    sample_size = 200
    return random_str, sample_size


@app.cell
def _(pl, random, random_str, sample_size):
    sample_data = pl.DataFrame(
        {
            col_name: [gen_fun() for _ in range(sample_size)]
            for (col_name, gen_fun) in {
                "name": random_str,
                "valA": random.random,
                "norm": random.gauss,
                "beta": lambda: random.betavariate(1.2, 0.8),
                "flag": lambda: random.choice([True, False]),
            }.items()
        }
    )
    sample_data
    return (sample_data,)


@app.cell
def _(mo):
    mo.notebook_location()
    return


@app.cell(hide_code=True)
def _(mo, sample_data):
    mo.md(rf"""
    ## Markdown で便利そうな色々

    - f を設定すると {sample_data['name'].n_unique()} みたいに f-string が使える
    - $\LaTeX$ もちゃんと書けるらしい

    /// details | Heads up

    `/// details | Heads up` で初めて `///` で終わるとこういう callout 的なのが[できるらしい](https://docs.marimo.io/guides/outputs/#details)
    ///
    """)
    return


@app.cell
def _(mo):
    # ui を md に含めるという発想
    slider = mo.ui.slider(1, 10, label="label is here")
    mo.md(f"Choose a value: {slider}")
    return


@app.cell
def _():
    # よく使いそうな UI
    # https://docs.marimo.io/api/inputs/
    return


@app.cell
def _(mo, sample_data):
    # これで stdout のが普通にターミナルっぽいフォントで出力される
    # https://docs.marimo.io/api/outputs/#console-outputs
    with mo.redirect_stdout():
      print(sample_data.describe())
    mo.output.append(sample_data.describe())
    mo.output.append(str(sample_data.describe()))
    return


@app.cell
def _(mo, plt, sample_data, sns):
    # _ で prepend すると名前かぶりが気にしなくてよくなるというのと， mo.ui.matplotlib で interactive に
    sns.histplot(data=sample_data, x="norm", bins=13)
    _ax = mo.ui.matplotlib(plt.gca()) # figure はだめ
    print(type(_ax))
    _ax
    return


@app.cell
def _(mo, plt):
    # mo.inspect でいい感じのヘルプ表示
    _fig, _ = plt.subplots()
    mo.inspect(_fig, methods=True)
    return


@app.cell
def _(mo):
    # https://docs.marimo.io/api/inputs/dictionary/
    first_name = mo.ui.text(placeholder="First name")
    last_name = mo.ui.text(placeholder="Last name")
    email = mo.ui.text(placeholder="Email", kind="email")

    dictionary = mo.ui.dictionary(
        {
            "First name": first_name,
            "Last name": last_name,
            "Email": email,
        }
    )
    return (dictionary,)


@app.cell
def _(dictionary, mo):
    mo.hstack(
      [dictionary, dictionary.value],
      justify="space-between"
    )
    return


if __name__ == "__main__":
    app.run()
