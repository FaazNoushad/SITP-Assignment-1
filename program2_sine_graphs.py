"""Program 2: plot 50, 100, and 150 Hz digital sine waves and their sum."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


def plot_sine(frequency, sample_rate, duration, output_folder):
    """Create and save a stem plot of a sampled sine wave."""
    sample_count = int(sample_rate * duration)
    sample_indices = np.arange(sample_count)
    time = sample_indices / sample_rate
    samples = np.sin(2 * np.pi * frequency * time)

    figure, axes = plt.subplots(figsize=(9, 4))
    markerline, _, _ = axes.stem(sample_indices, samples)
    plt.setp(markerline, markersize=4)
    axes.set_title(f"Digital sine wave: {frequency} Hz (sample rate {sample_rate} Hz)")
    axes.set_xlabel("Sample index n")
    axes.set_ylabel("Amplitude")
    axes.grid(True, alpha=0.35)
    figure.tight_layout()

    image_path = output_folder / f"sine_{frequency}Hz.png"
    figure.savefig(image_path, dpi=160)
    plt.close(figure)
    return time, samples


def main():
    """Generate one graph per frequency and a graph of their pointwise sum."""
    output_folder = Path(__file__).resolve().parent / "graphs"
    output_folder.mkdir(exist_ok=True)

    # Sampling at 1000 Hz is above twice the highest frequency (150 Hz).
    sample_rate = 1000
    duration = 0.1
    frequencies = (50, 100, 150)

    # All signals share the same sample times, so they can be added pointwise.
    signals = [plot_sine(f, sample_rate, duration, output_folder)
               for f in frequencies]
    combined = sum(signal[1] for signal in signals)
    sample_indices = np.arange(len(combined))

    figure, axes = plt.subplots(figsize=(10, 5))
    axes.stem(sample_indices, combined, basefmt=" ")
    axes.set_title("Pointwise sum: 50 Hz + 100 Hz + 150 Hz")
    axes.set_xlabel("Sample index n (sample rate = 1000 Hz)")
    axes.set_ylabel("Combined amplitude")
    axes.grid(True, alpha=0.35)

    # Show each component period in samples to make its frequency apparent.
    for row, frequency in enumerate(frequencies):
        period = sample_rate / frequency
        axes.text(0.02, 0.96 - 0.08 * row,
                  f"{frequency} Hz: {period:g} samples/cycle",
                  transform=axes.transAxes, va="top")

    figure.tight_layout()
    combined_path = output_folder / "linear_combination.png"
    figure.savefig(combined_path, dpi=160)
    plt.close(figure)

    print("Graphs saved in:", output_folder)
    print("Created sine_50Hz.png, sine_100Hz.png, sine_150Hz.png,")
    print("and linear_combination.png.")


if __name__ == "__main__":
    main()
