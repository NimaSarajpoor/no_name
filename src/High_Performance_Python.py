import marimo

__generated_with = "0.26.1"
app = marimo.App()


@app.cell
def _():
    # CPU time 
    # Memory
    # Disk I/O
    # Network Bandwidth

    # Storage --> Network --> (Maybe write locally?) --> RAM --> CPU (L1, L2 memory) 
    return


@app.cell
def _():
    import marimo as mo
    import numpy as np
    import time

    return mo, np, time


@app.cell
def _(time):
    def timing(func, *args, **kwargs):
        MAX_N_ITER = 1000
        TIMEOUT = 5.0

        cntr = 0
        time_total = 0
        for _ in range(MAX_N_ITER):
            if time_total > TIMEOUT:
                break
        
            start = time.time()
            func(*args, **kwargs)
            stop = time.time()
            diff = stop - start
            if diff > TIMEOUT:
                break
        
            time_total += diff
            cntr += 1

        return time_total/cntr

    return (timing,)


@app.cell
def _(np, timing):
    # func1 vs func2

    def func1(haystack, needle):
        return any(item == needle for item in haystack)

    def func2(haystack, needle):
        return any([item == needle for item in haystack])

    _arr = np.random.rand(10_000_000)
    _idx = 0
    print(timing(func1, _arr, _arr[_idx]))
    print(timing(func2, _arr, _arr[_idx]))


@app.cell
def _():
    # why func1 faster? TBD
    return


@app.cell
def _(mo):
    mo.md("""
    # 1. Profiling...
    """)


@app.cell
def _(mo):
    mo.md("""
    **Julia set problem:** The Julia set is a CPU-bound problem. It has explicit set of inputs, and that allow us to profile both CPU usage and RAM usage so we can understand which parts of our code are consuming two of our scarce computing resources.
    """)


@app.cell
def _():
    def update_z(z, c):
        """
        z and c are complex numbers
        """
        return z**2 + c


    # process looks like this:
    # For a given z and c, we update z
    # up to max_iter times. At each point
    # we update if abs(z) < 2. Otherwise, 
    # we beak out of loop
    return


if __name__ == "__main__":
    app.run()
