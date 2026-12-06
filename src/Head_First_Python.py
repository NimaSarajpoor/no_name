import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo

    return (mo,)


@app.cell
def _(mo):
    mo.md("""
    [python](https://docs.python.org/3/library/index.html) <br>
    python programmer --> python language on IDE --> python interpreter
    """)


@app.cell
def _(mo):
    mo.md("""
    Python standard library consists of different modules
    such as os, sys, json, etc. Each module comes with different
    set of functions. Let's check some...
    """)


@app.cell
def _():
    # the 'as _sys' is not needed... in marimo though, we do this to make sure the variable is stayed local for this cell.

    import sys as _sys 

    print('platform: ', _sys.platform)
    print('python version: ', _sys.version)
    print('-' * 50)

    import os as _os
    print('current directory: ', _os.getcwd())
    print('-' * 50)

    print('env vars: \n', _os.environ)
    print('-' * 50)


@app.cell
def _(mo):
    mo.md("""
    **Batteries Included** <br>
    It means python comes with its "rich" standard library
    that allows you to do lost of stuff. It consists of
    different useful modules like os, sys, datetime, etc
    that can be imported easily in your script... like:
    `import sys`
    """)


@app.cell
def _(mo):
    mo.md("""
    **line vs statement** <br>
    Typically, the end of the line marks the end of a statement in Python,
    but there can be exceptions to this general rule, and multiline lists are just one of them
    """)


@app.cell
def _(mo):
    mo.md("""
    Everything in python is object! "This" is a string object!
    """)


@app.cell
def _(mo):
    mo.md("""
    **list**
    """)


@app.cell
def _(mo):
    mo.md(
        f"""
        list('this') gives: {list('this')}
        """
    )


@app.cell
def _(mo):
    _lst = [1, 2, 1]
    _lst.remove(1)

    mo.md(
        f"""
        'lst=[1,2,1]; lst.remove(1) --> {_lst} \n'
        .remove(v) removes the first appearance v
        """
    )


@app.cell
def _():
    _lst = [1, 2, 1]
    print(_lst.pop())
    print('-' * 20)
    print(_lst)


@app.cell
def _():
    _lst1 = [1, 2, 3]
    _lst2 = _lst1
    _lst3 = _lst1.copy()

    print(id(_lst2) == id(_lst1))
    print(id(_lst3) == id(_lst1))


@app.cell
def _():
    # ToDo: 3. working with structured data 
    return


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
