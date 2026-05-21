from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


def main() -> None:
    """
    Small reproducible analysis script.

    The script creates a small dataset, prints summary statistics,
    and saves a simple plot. It uses the dependencies declared in
    pyproject.toml and locked in uv.lock.
    """

    output_dir = Path("outputs")
    output_dir.mkdir(exist_ok=True)

    data = pd.DataFrame(
        {
            "species": [
                "setosa",
                "setosa",
                "versicolor",
                "versicolor",
                "virginica",
                "virginica",
            ],
            "sepal_length": [5.1, 4.9, 7.0, 6.4, 6.3, 5.8],
            "sepal_width": [3.5, 3.0, 3.2, 3.2, 3.3, 2.7],
            "petal_length": [1.4, 1.4, 4.7, 4.5, 6.0, 5.1],
            "petal_width": [0.2, 0.2, 1.4, 1.5, 2.5, 1.9],
        }
    )

    print("Dataset preview:")
    print(data)

    print("\nAverage measurements by species:")
    summary = data.groupby("species", as_index=False).mean(numeric_only=True)
    print(summary)

    plt.figure(figsize=(8, 5))
    plt.bar(summary["species"], summary["sepal_length"])
    plt.title("Average sepal length by species")
    plt.xlabel("Species")
    plt.ylabel("Average sepal length")
    plt.tight_layout()

    output_path = output_dir / "iris_summary.png"
    plt.savefig(output_path, dpi=150)

    print(f"\nPlot saved to: {output_path}")


if __name__ == "__main__":
    main()