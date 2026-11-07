"""Generate Amdahl curves and compare measured reduction speedup."""

from pathlib import Path
import matplotlib.pyplot as plt


def amdahl(serial_fraction, workers):
    return 1 / (serial_fraction + (1 - serial_fraction) / workers)


def main():
    output_dir = Path(__file__).resolve().parent
    cores = list(range(1, 33))

    # Measurements from the recorded benchmark run.
    workers = [1, 2, 4, 8]
    median_ms = [189.302, 174.086, 184.874, 215.194]
    measured = [median_ms[0] / value for value in median_ms]

    fig, axes = plt.subplots(1, 2, figsize=(12, 4.8))

    axes[0].plot(
        cores,
        [amdahl(0.20, n) for n in cores],
        label="Amdahl prediction (S = 20%)",
    )
    axes[0].axhline(
        5, color="gray", linestyle="--", label="Infinite-core limit: 5×"
    )
    axes[0].scatter(
        [3], [amdahl(0.20, 3)],
        color="black", zorder=3, label="3 cores: 2.143×"
    )
    axes[0].set(
        title="Part 1: Amdahl Model",
        xlabel="Cores",
        ylabel="Theoretical speedup",
        xlim=(1, 32),
        ylim=(0, 5.5),
    )

    axes[1].plot(
        cores,
        [amdahl(0.05, n) for n in cores],
        label="Amdahl prediction (S = 5%)",
    )
    axes[1].plot(
        workers, measured, "o-",
        label="Measured pipeline speedup"
    )
    axes[1].set(
        title="Part 2: Prediction Versus Measurement",
        xlabel="Worker processes",
        ylabel="Speedup",
        xlim=(1, 8),
        xticks=workers,
    )

    for ax in axes:
        ax.grid(True, alpha=0.3)
        ax.legend(fontsize=8)

    fig.tight_layout()

    png_path = output_dir / "amdahl_curves.png"
    pdf_path = output_dir / "amdahl_curves.pdf"
    fig.savefig(png_path, dpi=200)
    fig.savefig(pdf_path)
    plt.close(fig)

    print(f"Saved: {png_path}")
    print(f"Saved: {pdf_path}")


if __name__ == "__main__":
    main()