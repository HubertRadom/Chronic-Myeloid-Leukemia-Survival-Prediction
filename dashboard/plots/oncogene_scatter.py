import plotly.graph_objects as go

from dashboard.DataLoader import get_days_levels_single_patient


def oncogene_scatter_plot(patient_id):
    days, levels = get_days_levels_single_patient(patient_id)
    levels = levels +0.0001#hack for log scale
    fig = go.Figure(data=go.Scatter(x=days, y=levels))
    fig.update_layout(
        title="Change of the oncogene level for the selected patient",
        xaxis_title="Days",
        yaxis_title="Oncogene level",
        hovermode="x",
    )
    fig.update_yaxes(type="log")
    return fig


if __name__ == "__main__":
    oncogene_scatter_plot(1)
