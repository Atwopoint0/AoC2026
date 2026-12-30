import plotly.graph_objects as go
from plotly.subplots import make_subplots
from collections import defaultdict, deque

ANCHORS = {1: 47+30j, 2: 29+59j, 3: 56+35j}
TARGET = 2026

def parse(file_name):
    adjacencies = defaultdict(set)
    with open(file_name) as file:
        for line in file:
            u, *vs = map(int, line.replace("-", ",").split(","))
            for v in vs:
                adjacencies[u].add(v)
                adjacencies[v].add(u)
    return adjacencies

def det(u, v):
    # 2d cross product, signed area of parallelogram span(u, v), ad - bc
    return (u.conjugate() * v).imag

def skew_coords(dist_a, dist_b, node):
    # Distances from two adjacent corners, dist(a, node) + i * dist(b, node)
    return dist_a[node] + dist_b[node] * 1j

def barycentric_coords(triangle):
     # Barycentric weights of the origin for the triangle, must sum to one
    x1, x2, x3 = triangle
    weights = (det(x2, x3), det(x3, x1), det(x1, x2))
    total = sum(weights)
    return [w / total for w in weights]

def bfs(adjacencies, start):
    dists = {start: 0}
    queue = deque([start])
    while queue:
        u = queue.popleft()
        next_dist = dists[u] + 1
        for v in adjacencies[u]:
            if v not in dists:
                dists[v] = next_dist
                queue.append(v)
    return dists

def adjacent_corner_distances(adjacencies):
    # BFS distances from adjacent corners
    corners = [u for u, vs in adjacencies.items() if len(vs) == 2]
    dist_a = bfs(adjacencies, corners[0])
    # Need adjacent corner to prevent colinearity in part 2
    side_dist = min(dist_a[c] for c in corners[1:]) 
    corner_b = next(c for c in corners[1:] if dist_a[c] == side_dist) 
    dist_b = bfs(adjacencies, corner_b)
    return dist_a, dist_b, side_dist, corners

def part_1(dist_a, dist_b, side_dist):
    # Centre is side length (L1-norm) distance away from adjacent corners
    return next(u for u in dist_a if dist_a[u] == dist_b[u] == side_dist)

def part_2(dist_a, dist_b):
    # BFS derived coordinates are an oblique coordinate system.
    target = skew_coords(dist_a, dist_b, TARGET)
    # Translate the three anchor positions so the target is the orign
    offsets = [skew_coords(dist_a, dist_b, k) - target for k in ANCHORS]
    # Barycentric weights of the origin relative to the translated anchors
    weights = barycentric_coords(offsets)
    # Equivalent to the target's position relative to the original anchors
    coord = sum(w * c for w, c in zip(weights, ANCHORS.values()))
    # Apply weights to anchors' Cartesian positions for target's Cartesian coordinates
    return (round(coord.real), round(coord.imag))

def day_06():
    adjacencies = parse("day06.txt")
    dist_a, dist_b, side_dist, corners = adjacent_corner_distances(adjacencies)
    plot_grid(dist_a, dist_b, corners, side_dist)
    return part_1(dist_a, dist_b, side_dist), part_2(dist_a, dist_b)

def plot_grid(dist_a, dist_b, corners, side_dist):
    corner_a, *others = corners
    corner_b = min(others, key=lambda c: dist_a[c])
    corner_c = next(c for c in others if c != corner_b)
    corner_d = next(c for c in corners if c not in (corner_a, corner_b, corner_c))
    centre = part_1(dist_a, dist_b, side_dist)
    bfs = lambda u: skew_coords(dist_a, dist_b, u)
    target_bfs = bfs(TARGET)
    translated = lambda u: bfs(u) - target_bfs
    target_cart = complex(*part_2(dist_a, dist_b))
    cart = lambda u: sum(
        w * p
        for w, p in zip(
            barycentric_coords([
                bfs(k) - bfs(u) for k in ANCHORS
            ]),
            ANCHORS.values(),
        )
    )
    anchor_relative = lambda u: cart(u) - target_cart
    
    systems = [
        ("BFS coordinates", bfs),
        ("Translated BFS coordinates", translated),
        ("Anchor-relative Cartesian coordinates", anchor_relative),
        ("Recovered Cartesian coordinates", cart),
    ]

    nodes = {
        "Corner A": (corner_a, "magenta", "square"),
        "Corner B": (corner_b, "magenta", "square"),
        "Corner C": (corner_c, "magenta", "square"),
        "Corner D": (corner_d, "magenta", "square"),
        **{
            f"Anchor {k}": (k, "cyan", "diamond") for k in ANCHORS
        },
        "Target": (TARGET, "yellow", "star"),
        "Centre": (centre, "white", "cross")
    }

    fig = make_subplots(rows=2, cols=2, subplot_titles=[name for name, _ in systems], vertical_spacing=0.08)

    ordered_corners = [corner_a, corner_b, corner_d, corner_c, corner_a]
    for i, (name, coordinate) in enumerate(systems):
        row, col = divmod(i, 2)
        row += 1
        col += 1
        points = [coordinate(u) for u in ordered_corners]
        fig.add_scatter(
            x=[p.real for p in points],
            y=[p.imag for p in points],
            mode="lines",
            line_color="lightgray",
            row=row, col=col
        )

        points = [coordinate(k) for k in ANCHORS]
        points.append(points[0])

        fig.add_scatter(
            x=[p.real for p in points],
            y=[p.imag for p in points],
            mode="lines",
            line=dict(color="royalblue"),
            name="Barycentric triangle",
            row=row, col=col
        )

        for label, (node, color, symbol) in nodes.items():
            p = coordinate(node)
            fig.add_scatter(
                x=[p.real],
                y=[p.imag],
                mode="markers+text",
                text=[label],
                textposition="top center",
                marker_color=color,
                marker_symbol=symbol,
                name=label,
                row=row, col=col
            )

    fig.update_layout(
        title="Day 6, Light coordinate systems",
        template="plotly_dark",
        width=1500,
        height=1300,
        showlegend=False,
    )

    for i in range(1, 5):
        xaxis = "x" if i == 1 else f"x{i}"
        fig.update_xaxes(
            zerolinecolor='DimGrey', 
            row=(i - 1) // 2 + 1, col=(i - 1) % 2 + 1
        )
        fig.update_yaxes(
            zerolinecolor='DimGrey',
            scaleanchor=xaxis, scaleratio=1,
            row=(i - 1) // 2 + 1, col=(i - 1) % 2 + 1
        )

    fig.show()

print(day_06())

