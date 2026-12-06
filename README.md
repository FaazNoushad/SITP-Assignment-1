# Assignment 1 — Signals and Systems

**Assigned by Prof. Saroj Meher**

The two assignment questions are implemented as two separate Python programs.
Comments and function names explain what each part does.

## Program 1: convolution and correlation

Submitted filename: `a1_bsdbg2405.py`. Run:

```text
python a1_bsdbg2405.py
```

Enter the two finite sequences when prompted. Separate samples with spaces or
commas (for example, `1 2 3` and `4, 5`). The program displays full linear
convolution values with their output indices, then cross-correlation values
with their lag values. Its convention is `r_xy[k] = sum_n x[n] y[n-k]`.

## Program 2: sinusoidal signal graphs

Install the graphing dependencies if needed:

```text
python -m pip install numpy matplotlib
```

Submitted filename: `a2_bsdbg2405.py`. Run:

```text
python a2_bsdbg2405.py
```

The program saves five figures in the `graphs` folder: one each for 50, 100,
and 150 Hz, their equal-weight pointwise sum, and an additional weighted sum.
Each signal uses `x[n] = sin(2*pi*f*n/Fs)`, sample rate `Fs = 2400 Hz`, and a
20 ms window (48 samples). This displays 1, 2, and 3 cycles respectively; the
plots label the period and sample count for each frequency. The weighted
example is `0.8*s50[n] + 0.5*s100[n] + 0.3*s150[n]`. The equal-weight sum
remains included to directly show the point-to-point addition in the question.
The combined result PDF is `result_bsdbg2405.pdf`.
