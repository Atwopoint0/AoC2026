import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import math
from plotly.colors import qualitative
from collections import Counter


def parse(file_name):
    with  open(file_name) as file:
        return file.read().splitlines()

def min_seq(barcode):
    for size in range(1, len(barcode) + 1):
        if all(len(set(barcode[i::size]) - {"?"}) <= 1 for i in range(size)):
            # Ensure enough wildcards "?"
            return size

def part_1(barcodes):
    return sum(map(min_seq, barcodes))

def part_2(barcodes):
    return min_seq("".join(barcodes)) 

def day_04():
    barcodes = parse("day04.txt")
    visualise(barcodes)
    return part_1(barcodes), part_2(barcodes)

def visualise(barcodes):
    barcode = "".join(barcodes)
    k = min_seq(barcode)

    instructions = []
    for i in range(k):
        known = set(barcode[i::k]) - {"?"}
        instructions.append(
            next(iter(known)) if known else "r"
        )

    colours = {
        "r": "red",
        "o": "orange",
        "y": "yellow",
        "g": "green",
        "b": "blue",
        "v": "violet",
    }

    # Arrange instructions into a nearly square grid.
    width = math.ceil(math.sqrt(k))
    height = math.ceil(k / width)

    z = []
    hover = []

    for row in range(height):
        zr, hr = [], []

        for col in range(width):
            i = row * width + col

            if i < k:
                zr.append(list(colours).index(instructions[i]))
                hr.append(
                    f"Instruction {i + 1}: {instructions[i]}"
                )
            else:
                zr.append(None)
                hr.append("")

        z.append(zr)
        hover.append(hr)

    fig = go.Figure(go.Heatmap(
        z=z,
        text=[
            [instructions[row * width + col]
            if row * width + col < k else ""
            for col in range(width)]
            for row in range(height)
        ],
        hovertemplate="%{text}<extra></extra>",
        colorscale=[
            [0, colours["r"]],
            [0.2, colours["o"]],
            [0.4, colours["y"]],
            [0.6, colours["g"]],
            [0.8, colours["b"]],
            [1, colours["v"]],
        ],
        zmin=0,
        zmax=5,
        showscale=False,
        xgap=2,
        ygap=2,
    ))

    fig.update_layout(
        title="Day 4, Printer instruction sequence",
        template="plotly_dark",
        height=1000,
        width=1000,
        xaxis=dict(visible=False, constrain="domain"),
        yaxis=dict(visible=False, autorange="reversed"),
    )

    fig.show()

day_04()