#!/usr/bin/env python3
import argparse
import math
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import pandas as pd
import seaborn as sns

METRIC_COLUMNS = {
    "average": "average_price",
    "median": "median_price",
    "min": "min_price",
    "max": "max_price",
}
METRIC_NAMES = {
    "average": "mean",
    "median": "median",
    "min": "minimum",
    "max": "maximum",
}
COLOR = "#2f6f5e"
TEXT = "#1f2937"
MUTED = "#6b7280"
GRID = "#e5e7eb"


def load_frame(csv_path, metric):
    frame = pd.read_csv(csv_path, parse_dates=["date"])
    column = METRIC_COLUMNS[metric]
    frame = frame[["date", column, "product_count"]].dropna().sort_values("date")
    if frame.empty:
        raise SystemExit("no rows to plot in " + csv_path)
    return frame, column


def subtitle_for(frame, metric, bucket):
    if bucket == "day":
        phrase = "Daily {} of available prices".format(METRIC_NAMES[metric])
    else:
        prefix = "Weekly" if bucket == "week" else "Monthly"
        phrase = "{} {} of daily prices".format(prefix, METRIC_NAMES[metric])
    start = frame["date"].iloc[0].strftime("%Y-%m-%d")
    end = frame["date"].iloc[-1].strftime("%Y-%m-%d")
    count = int(frame["product_count"].iloc[-1])
    return "{}, {} to {}, {} products on latest day".format(phrase, start, end, count)


def add_series(ax, frame, column, metric, bucket, title, compact=False):
    values = frame[column].astype(float)
    low = float(values.min())
    high = float(values.max())
    span = high - low
    if span < 1e-9:
        pad = max(abs(high) * 0.08, 1.0)
    else:
        pad = max(span * 0.18, abs(high) * 0.02)
    bottom = max(0.0, low - pad)
    top = high + pad

    sns.lineplot(
        data=frame,
        x="date",
        y=column,
        ax=ax,
        color=COLOR,
        linewidth=1.8 if compact else 2.6,
        errorbar=None,
        zorder=3,
    )
    ax.set_ylim(bottom, top)
    ax.fill_between(frame["date"], values, bottom, color=COLOR, alpha=0.10, linewidth=0, zorder=2)

    title_size = 13 if compact else 20
    subtitle_size = 9 if compact else 11.5
    label_size = 8.5 if compact else 10.5
    pad = 24 if compact else 34
    ax.set_title(title, loc="left", fontsize=title_size, fontweight="bold", color=TEXT, pad=pad)
    ax.text(
        0,
        1.018 if compact else 1.025,
        subtitle_for(frame, metric, bucket),
        transform=ax.transAxes,
        fontsize=subtitle_size,
        color=MUTED,
        ha="left",
        va="bottom",
    )

    last_x = frame["date"].iloc[-1]
    last_y = float(values.iloc[-1])
    ax.scatter(
        [last_x],
        [last_y],
        s=30 if compact else 58,
        color=COLOR,
        edgecolor="white",
        linewidth=1.4,
        zorder=5,
    )
    ax.annotate(
        "€{:,.2f}".format(last_y),
        xy=(last_x, last_y),
        xytext=(0, 10 if compact else 13),
        textcoords="offset points",
        ha="right",
        va="bottom",
        fontsize=8.5 if compact else 11.5,
        fontweight="bold",
        color=TEXT,
        zorder=6,
    )

    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda value, _: "€{:,.0f}".format(value)))
    span_days = (frame["date"].iloc[-1] - frame["date"].iloc[0]).days
    if span_days <= 150:
        ax.xaxis.set_major_locator(
            mdates.AutoDateLocator(minticks=4, maxticks=6 if compact else 7)
        )
        ax.xaxis.set_major_formatter(mdates.DateFormatter("%b %d"))
    elif span_days <= 1500:
        ax.xaxis.set_major_locator(
            mdates.AutoDateLocator(minticks=4, maxticks=6 if compact else 8)
        )
        ax.xaxis.set_major_formatter(mdates.DateFormatter("%b %Y"))
    else:
        ax.xaxis.set_major_locator(
            mdates.AutoDateLocator(minticks=4, maxticks=6 if compact else 8)
        )
        ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
    ax.tick_params(axis="both", labelsize=label_size, colors=MUTED)
    ax.set_xlabel("")
    ax.set_ylabel("Price (EUR)" if not compact else "")
    ax.grid(axis="y", color=GRID, linewidth=0.8)
    ax.grid(axis="x", visible=False)
    sns.despine(ax=ax, top=True, right=True, left=True, bottom=False)


def configure_theme():
    sns.set_theme(
        style="whitegrid",
        context="notebook",
        rc={
            "figure.facecolor": "#ffffff",
            "axes.facecolor": "#ffffff",
            "axes.edgecolor": "#d1d5db",
            "axes.labelcolor": MUTED,
            "text.color": TEXT,
            "xtick.color": MUTED,
            "ytick.color": MUTED,
            "grid.color": GRID,
            "font.family": "sans-serif",
        },
    )


def render_single(csv_path, out_path, metric, bucket, title, dpi):
    configure_theme()
    frame, column = load_frame(csv_path, metric)
    fig, ax = plt.subplots(figsize=(12.2, 6.4), dpi=dpi)
    add_series(ax, frame, column, metric, bucket, title)
    fig.tight_layout(pad=1.8)
    fig.savefig(out_path, dpi=dpi, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def render_grid(csv_paths, titles, out_path, metric, bucket, dpi, columns):
    configure_theme()
    count = len(csv_paths)
    columns = max(1, min(columns, count))
    rows = int(math.ceil(count / columns))
    fig, axes = plt.subplots(rows, columns, figsize=(15.5, 4.9 * rows), dpi=dpi)
    if count == 1:
        axes = [axes]
    else:
        axes = list(axes.flatten())
    for index, csv_path in enumerate(csv_paths):
        frame, column = load_frame(csv_path, metric)
        title = titles[index] if index < len(titles) else Path(csv_path).stem
        add_series(axes[index], frame, column, metric, bucket, title, compact=True)
    for ax in axes[count:]:
        ax.axis("off")
    fig.tight_layout(pad=1.4, h_pad=3.2, w_pad=1.6)
    fig.savefig(out_path, dpi=dpi, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description="Plot Geizhals aggregate CSV files with seaborn.")
    parser.add_argument("csv", nargs="+")
    parser.add_argument("--out", required=True)
    parser.add_argument("--metric", choices=("average", "median", "min", "max"), default="median")
    parser.add_argument("--bucket", choices=("day", "week", "month"), default="month")
    parser.add_argument("--title", action="append", default=[])
    parser.add_argument("--grid", action="store_true")
    parser.add_argument("--cols", type=int, default=2)
    parser.add_argument("--dpi", type=int, default=180)
    args = parser.parse_args()
    target = Path(args.out)
    target.parent.mkdir(parents=True, exist_ok=True)
    if args.grid or len(args.csv) > 1:
        render_grid(args.csv, args.title, args.out, args.metric, args.bucket, args.dpi, args.cols)
    else:
        title = args.title[0] if args.title else "Geizhals {} price".format(args.metric)
        render_single(args.csv[0], args.out, args.metric, args.bucket, title, args.dpi)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
