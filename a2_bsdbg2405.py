"""Program 2: plot sampled sine waves and their pointwise combinations."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


def style_axes(axes):
    """Apply consistent labels, limits, and a light grid to a signal plot."""
    axes.set_xlabel("Sample index n")
    axes.set_ylabel("Amplitude")
    axes.set_xlim(0, 47)
    axes.set_xticks(np.arange(0, 48, 4))
    axes.set_ylim(-1.15, 1.15)
    axes.grid(True, linestyle="--", linewidth=0.7, alpha=0.45)
    axes.axhline(0, color="#333333", linewidth=0.9)


def make_stem_plot(axes, sample_indices, values, color):
    """Draw stems and connect adjacent samples with a thin dashed line."""
    # The dashed line helps the eye follow the sequence while stems retain
    # the discrete-time sample display.
    axes.plot(sample_indices, values, linestyle="--", linewidth=0.8,
              color=color, alpha=0.65, zorder=2)
    markerline, stemlines, baseline = axes.stem(
        sample_indices, values, linefmt=color, markerfmt="o", basefmt=" "
    )
    plt.setp(markerline, markersize=4.5, markerfacecolor=color)
    plt.setp(stemlines, linewidth=1.15, alpha=0.8)
    return markerline


def save_individual_signal(frequency, samples, sample_indices, sample_rate,
                           output_folder, color):
    """Save one annotated, high-resolution plot for a sine-wave frequency."""
    period_samples = sample_rate / frequency
    cycles_in_window = frequency * len(samples) / sample_rate
    title = (
        f"{frequency} Hz Signal ({cycles_in_window:g} cycle"
        f"{'s' if cycles_in_window != 1 else ''} in 20 ms | "
        f"T = {1000 / frequency:.2f} ms = {period_samples:g} samples)"
    )

    figure, axes = plt.subplots(figsize=(10, 4.4))
    make_stem_plot(axes, sample_indices, samples, color)
    style_axes(axes)
    axes.set_title(title, loc="left", fontsize=13, fontweight="bold", pad=12)
    figure.suptitle("Discrete-Time Sinusoidal Signals (Fs = 2400 Hz, Window = 20 ms)",
                    fontsize=15, fontweight="bold", y=0.99)
    figure.tight_layout(rect=(0, 0, 1, 0.92))
    figure.savefig(output_folder / f"sine_{frequency}Hz.png", dpi=300,
                   bbox_inches="tight")
    plt.close(figure)


def save_combination(values, sample_indices, output_folder, filename, title,
                     color, peak_text):
    """Save a pointwise signal combination with an informative plot title."""
    figure, axes = plt.subplots(figsize=(10, 4.8))
    make_stem_plot(axes, sample_indices, values, color)
    axes.set_xlabel("Sample index n (Fs = 2400 Hz; time window = 20 ms)")
    axes.set_xlim(0, 47)
    axes.set_xticks(np.arange(0, 48, 4))
    axes.set_ylim(min(-2.0, float(np.min(values)) - 0.2),
                  max(2.0, float(np.max(values)) + 0.2))
    axes.set_ylabel("Amplitude")
    axes.grid(True, linestyle="--", linewidth=0.7, alpha=0.45)
    axes.axhline(0, color="#333333", linewidth=0.9)
    axes.set_title(f"{title} ({peak_text})", loc="left", fontsize=13,
                   fontweight="bold", pad=12)
    figure.tight_layout()
    figure.savefig(output_folder / filename, dpi=300, bbox_inches="tight")
    plt.close(figure)


def main():
    """Generate three frequency plots, an equal sum, and a weighted sum."""
    output_folder = Path(__file__).resolve().parent / "graphs"
    output_folder.mkdir(exist_ok=True)

    # At Fs=2400 Hz, a 20 ms window contains 48 samples and 1/2/3 cycles.
    sample_rate = 2400
    sample_count = 48
    sample_indices = np.arange(sample_count)
    frequencies = (50, 100, 150)
    colors = ("#277DA1", "#43AA55", "#F28E2B")

    # Generate all three signals at matching sample times for pointwise addition.
    signals = {
        frequency: np.sin(2 * np.pi * frequency * sample_indices / sample_rate)
        for frequency in frequencies
    }

    for frequency, color in zip(frequencies, colors):
        save_individual_signal(frequency, signals[frequency], sample_indices,
                               sample_rate, output_folder, color)

    # Equal weights show the assignment's ordinary point-to-point addition.
    equal_sum = sum(signals[frequency] for frequency in frequencies)
    save_combination(
        equal_sum, sample_indices, output_folder, "linear_combination.png",
        "Pointwise Sum: s50[n] + s100[n] + s150[n]", "#C83E4D",
        f"peak amplitude = {np.max(np.abs(equal_sum)):.3f}",
    )

    # A separate weighted example uses coefficients different from the reference.
    weights = {50: 0.8, 100: 0.5, 150: 0.3}
    weighted_sum = sum(weights[f] * signals[f] for f in frequencies)
    weighted_title = (
        "Weighted Sum: 0.8*s50[n] + 0.5*s100[n] + 0.3*s150[n]"
    )
    save_combination(
        weighted_sum, sample_indices, output_folder, "weighted_combination.png",
        weighted_title, "#7B2CBF",
        f"peak amplitude = {np.max(np.abs(weighted_sum)):.3f}",
    )

    print("Graphs saved in:", output_folder)
    print("Created three individual signals, their equal-weight pointwise sum,")
    print("and a separate weighted sum using coefficients 0.8, 0.5, and 0.3.")


if __name__ == "__main__":
    main()
