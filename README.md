# Assignment 1 — Signals and Systems

**Assigned by Prof. Saroj Meher**

The two assignment questions are implemented as two separate Python programs.
Comments and function names explain what each part does.

## Program 1: convolution and correlation

Run:

```text
python program1_convolution_correlation.py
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

Run:

```text
python program2_sine_graphs.py
```

The program saves four figures in the `graphs` folder: one each for 50, 100,
and 150 Hz, plus their pointwise sum. Each signal uses
`x[n] = sin(2*pi*f*n/Fs)`, sample rate `Fs = 1000 Hz`, and duration `0.1 s`.
This gives 100 samples per signal and 5, 10, and 15 cycles respectively. The
combined plot labels the component periods in samples (20, 10, and about 6.67)
to make the frequencies readable.
