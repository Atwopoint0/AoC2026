from collections import Counter
from math import prod
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import numpy as np

def parse(file_name):
    with open(file_name) as file:
        id_list = [int(id) for id in file.read().split("\n")]
    return Counter(id_list)

def part_1(counts, threshold):
    return prod(
        sorted(counts.keys(), key=counts.get, reverse=True)[:threshold]
    )

def part_2(counts, threshold):
    return prod(
        sorted(counts.keys(), key=counts.get, reverse=False)[:threshold]
    )

def day_01():
    threshold = 3
    counts = parse("day01.txt")
    visualise(counts)
    return part_1(counts, threshold), part_2(counts, threshold)

def visualise(counts):
    ids = list(counts.keys())
    freqs = np.array(list(counts.values()))
    median = np.median(freqs)

    # Identify unusually high/low frequencies
    high = freqs > median + 1
    low = freqs < median - 1
    normal = ~(high | low)

    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=np.array(ids)[normal],
        y=freqs[normal],
        mode="markers",
        name="Typical frequencies",
        marker=dict(color="gray", size=6, opacity=0.5)
    ))

    fig.add_trace(go.Scatter(
        x=np.array(ids)[high],
        y=freqs[high],
        mode="markers",
        name="High frequencies",
        marker=dict(color="magenta", size=12)
    ))

    fig.add_trace(go.Scatter(
        x=np.array(ids)[low],
        y=freqs[low],
        mode="markers",
        name="Low frequencies",
        marker=dict(color="cyan", size=12)
    ))

    fig.add_hline(
        y=median,
        line_dash="dash",
        annotation_text=f"Median: {median:g}"
    )

    fig.update_layout(
        title="Day 1, Frequency Anomalies",
        template="plotly_dark",
        xaxis_title="ID",
        yaxis_title="Frequency",
    )

    fig.show()

print(day_01())
