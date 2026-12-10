"""Draw the two result charts from the CSV files."""

import csv

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

COLORS = {
    "Bubble Sort": "#d55e00",
    "Insertion Sort": "#e69f00",
    "Merge Sort": "#0072b2",
    "Quick Sort": "#cc79a7",
    "Heap Sort": "#009e73",
    "Linear Search": "#d55e00",
    "Binary Search": "#0072b2",
}


def read_csv(path):
    with open(path) as file:
        return list(csv.DictReader(file))


def draw_charts():
    draw_sorting_chart(read_csv("results/sorting_results.csv"))
    draw_search_chart(read_csv("results/search_results.csv"))


def draw_sorting_chart(rows):
    """One panel per input order, one line per algorithm."""
    figure, axes = plt.subplots(1, 3, figsize=(14, 4.5), sharey=True)
    for axis, order in zip(axes, ["random", "sorted", "reversed"]):
        for name in ["Bubble Sort", "Insertion Sort", "Merge Sort", "Quick Sort", "Heap Sort"]:
            points = [(int(r["size"]), float(r["seconds"])) for r in rows
                      if r["algorithm"] == name and r["input_order"] == order]
            axis.plot([p[0] for p in points], [p[1] for p in points],
                      marker="o", label=name, color=COLORS[name])
        axis.set_xscale("log")
        axis.set_yscale("log")
        axis.set_title(f"{order.capitalize()} input")
        axis.set_xlabel("Number of items (n)")
        axis.grid(alpha=0.3)
    axes[0].set_ylabel("Time in seconds")
    axes[0].legend()
    figure.tight_layout()
    figure.savefig("results/sorting_chart.png", dpi=150)
    plt.close(figure)


def draw_search_chart(rows):
    """Time per search against list size, one line per algorithm."""
    figure, axis = plt.subplots(figsize=(7, 4.5))
    for name in ["Linear Search", "Binary Search"]:
        points = [(int(r["size"]), float(r["microseconds_per_search"]))
                  for r in rows if r["algorithm"] == name]
        axis.plot([p[0] for p in points], [p[1] for p in points],
                  marker="o", label=name, color=COLORS[name])
    axis.set_xscale("log")
    axis.set_yscale("log")
    axis.set_xlabel("Number of items (n)")
    axis.set_ylabel("Time per search in microseconds")
    axis.legend()
    axis.grid(alpha=0.3)
    figure.tight_layout()
    figure.savefig("results/search_chart.png", dpi=150)
    plt.close(figure)
