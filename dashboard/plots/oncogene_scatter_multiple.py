import plotly.graph_objects as go

from dashboard.DataLoader import get_days_levels_multiple_patients


def oncogene_scatter_plot_multiple(patients_id):
    days, levels = get_days_levels_multiple_patients(patients_id.split(','))
    fig = go.Figure()
    for i in range(len(days)):
        fig.add_trace(go.Scatter(x=days[i], y=levels[i]))
    return fig


if __name__ == "__main__":
    oncogene_scatter_plot_multiple(1)
