import plotly.graph_objects as go

from dashboard.DataLoader import get_days_levels_single_patient


def oncogene_scatter_plot(patient_id):
    days, levels = get_days_levels_single_patient(patient_id)
    fig = go.Figure(data=go.Scatter(x=days, y=levels))
    return fig


if __name__ == "__main__":
    oncogene_scatter_plot(1)
