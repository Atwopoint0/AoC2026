from itertools import permutations
import plotly.graph_objects as go
import plotly.express as px


def parse(file_name):
    with open(file_name) as file:
        return {
            complex(x, y)
            for y, line in enumerate(file)
            for x, char in enumerate(line) if char == "#"
        } 

def is_square(trees, a, b):
    d = b - a
    # Count positive semi-open quadrant only
    if d.real <= 0 or d.imag < 0:
        return False
    v = d * 1j
    return a + v in trees and b + v in trees

def valid_squares(trees):
    return [
        (a, b) for a, b in permutations(trees, 2) if is_square(trees, a, b)
    ]

def part_1(squares):
    return sum((b - a).imag == 0 for a, b in squares)

def part_2(squares):
    return len(squares)

def day_03():
    trees = parse("day03.txt")
    squares = valid_squares(trees)
    visualise(trees, squares)
    return part_1(squares), part_2(squares)

def visualise(trees, squares):
    # Filter Part 1: horizontal squares only
    squares = [
        (a, b) for a, b in squares
        if (b - a).imag == 0
    ]

    # Deduplicate geometric squares
    unique = {}

    for a, b in squares:
        v = (b - a) * 1j
        corners = (a, b, b + v, a + v)
        unique[frozenset(corners)] = corners

    if not unique:
        print("No squares found.")
        return

    # Calculate square side lengths
    lengths = [
        abs(corners[1] - corners[0])
        for corners in unique.values()
    ]

    min_len = min(lengths)
    max_len = max(lengths)

    # Map side lengths to Viridis colours
    normalized = [
        (length - min_len) / (max_len - min_len)
        if max_len != min_len else 0.5
        for length in lengths
    ]

    colours = px.colors.sample_colorscale(
        "Viridis", normalized
    )

    fig = go.Figure()

    # Draw squares
    for corners, colour in zip(unique.values(), colours):
        closed = corners + (corners[0],)

        fig.add_trace(go.Scatter(
            x=[p.real for p in closed],
            y=[p.imag for p in closed],
            mode="lines",
            line=dict(
                color=colour,
                width=0.4,
            ),
            hoverinfo="skip",
            showlegend=False
        ))

    # Draw trees
    fig.add_trace(go.Scatter(
        x=[p.real for p in trees],
        y=[p.imag for p in trees],
        mode="markers",
        marker=dict(
            size=3,
            color="white",
            opacity=0.65
        ),
        name="Trees"
    ))

    # Layout
    fig.update_layout(
        title=f"Day 3, Unique Squares",
        template="plotly_dark",
        width=1200,
        height=1200,
        xaxis=dict(
            title="X",
            scaleanchor="y",
            scaleratio=1,
        ),
        yaxis=dict(
            title="Y",
            autorange="reversed",
        ),
    )

    fig.show()


print(day_03())