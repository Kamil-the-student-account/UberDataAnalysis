from data import *
import plotly.graph_objects as go

def plot_average_km_cost(start = 1, end = 100, chunks = 10):
    average_km_cost = count_average_km_cost(start, end, chunks)

    edges = np.linspace(start, end, chunks + 1)
    labels = [f"{a:.0f}-{b:.0f} km" for a, b in zip(edges[:-1], edges[1:])]

    fig = go.Figure(
        go.Bar(
            x = labels,
            y = average_km_cost,
            marker = dict(color = average_km_cost, colorscale = "Tealgrn"),
            textposition = "outside",
        )
    )

    fig.update_layout(
        barmode="stack",
        template = "plotly_dark",
        plot_bgcolor = "rgba(0,0,0,0)",
        paper_bgcolor = "rgba(0,0,0,0)",
        showlegend=False,
        bargap = 0.25,
        title = dict(text = "Average km cost in distance ranges", x = 0.5),
        xaxis_title = "Distance",
        yaxis_title = "Cost",
        margin = dict(l = 60, r = 30, t = 80, b = 60),
    )
    fig.show()
