"""Program 1: calculate convolution and cross-correlation of two sequences."""


def convolution(x, y):
    """Return the full linear convolution of two finite input sequences."""
    result = [0.0] * (len(x) + len(y) - 1)
    # Multiply every pair of samples and add products at their output index.
    for i, x_value in enumerate(x):
        for j, y_value in enumerate(y):
            result[i + j] += x_value * y_value
    return result


def cross_correlation(x, y):
    """Return r_xy[k] = sum_n x[n] * y[n-k], along with its lag values."""
    # Cross-correlation is convolution with the second sequence reversed.
    values = convolution(x, list(reversed(y)))
    # Label each output with the lag represented by its position.
    lags = list(range(-(len(y) - 1), len(x)))
    return lags, values


def read_sequence(prompt):
    """Read one or more real-valued samples separated by spaces or commas."""
    while True:
        entered = input(prompt).replace(",", " ").split()
        try:
            sequence = [float(value) for value in entered]
            if sequence:
                return sequence
        except ValueError:
            pass
        print("Enter one or more numbers, separated by spaces or commas.")


def main():
    """Get two arbitrary sequences and print their convolution and correlation."""
    print("Enter each sequence in sample order, from left to right.")
    x = read_sequence("Sequence x[n]: ")
    y = read_sequence("Sequence y[n]: ")

    conv = convolution(x, y)
    conv_indices = list(range(len(conv)))
    corr_lags, corr = cross_correlation(x, y)

    print("\nLinear convolution x*y:")
    print("  output indices:", conv_indices)
    print("  output values: ", [round(value, 6) for value in conv])
    print("\nCross-correlation r_xy[k] = sum_n x[n] y[n-k]:")
    print("  lag values:    ", corr_lags)
    print("  output values: ", [round(value, 6) for value in corr])


if __name__ == "__main__":
    main()
