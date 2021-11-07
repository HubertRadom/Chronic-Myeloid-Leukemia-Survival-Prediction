import plotly.graph_objects as go

from dashboard.DataLoader import get_data_for_scatter_plot


def oncogene_scatter_plot(patient_id):
    days, levels = get_data_for_scatter_plot(patient_id)
    fig = go.Figure(data=go.Scatter(x=days, y=levels))
    # fig.show()
    return fig


if __name__ == "__main__":
    oncogene_scatter_plot(1)
