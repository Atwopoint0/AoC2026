import plotly.graph_objects as go
import numpy as np
 
def parse(file_name, pattern):
    with open(file_name) as file:
        program_str = file.read().strip()
    return [pattern.index(char) for char in program_str]
 
def forward_mod_dist(a, b, base):
    return base - (a - b) % base
 
def check_missing(program, base):
    return next((idx for idx in range(1, base - 1) if idx in program), 0)
 
def part_1(program, base):
    return sum(forward_mod_dist(a, b, base) for a, b in zip([0, *program], program))
 
def part_2(program, base):
    return (base * len(program) - (base - check_missing(program, base)))
 
def day_02():
    rainbow = "roygbv"
    base = len(rainbow)
    program = parse("day02.txt", rainbow)
    visualise(program, base)
    return part_1(program, base), part_2(program, base)

def visualise(program, base):
    names = ["Red", "Orange", "Yellow", "Green", "Blue", "Violet"]
    colours = ["#ff3333", "#ff9900", "#ffff33", "#33cc66", "#3388ff", "#bb55dd"]

    # Include initial red state
    sequence = [0, *program]
    transitions = list(zip(sequence[:-1], sequence[1:]))
    distances = [forward_mod_dist(a, b, base) for a, b in transitions]
    positions = np.arange(len(sequence))

    fig = go.Figure()

    # Connecting line
    fig.add_trace(
        go.Scatter(
            x=positions,
            y=sequence,
            mode="lines",
            line_color="gray",
            hoverinfo="skip",
            name="Sequence"
        )
    )

    # Colour points
    fig.add_trace(
        go.Scatter(
            x=positions,
            y=sequence,
            mode="markers",
            marker_color=[colours[c] for c in sequence],
            customdata=[
                [
                    names[c],
                    names[sequence[i-1]] if i > 0 else "Start",
                    distances[i-1] if i > 0 else 0
                ]
                for i, c in enumerate(sequence)
            ],
            hovertemplate=(
                "Position: %{x}<br>"
                "Colour: %{customdata[0]}<br>"
                "Previous: %{customdata[1]}<br>"
                "Forward distance: %{customdata[2]}"
                "<extra></extra>"
            ),
            name="Colours"
        )
    )

    fig.update_xaxes(range=[-1, len(sequence) + 1])

    fig.update_layout(
        title="Day 2, Colour Timeline",
        xaxis_title="Position",
        yaxis=dict(
            tickvals=list(range(6)),
            ticktext=names,
        ),
        width=8000,
        height=400,
        template="plotly_dark",
        showlegend=False,
    )

    fig.show()

print(day_02())