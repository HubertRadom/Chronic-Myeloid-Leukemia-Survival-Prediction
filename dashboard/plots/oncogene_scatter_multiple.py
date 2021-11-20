import plotly.graph_objects as go

from dashboard.DataLoader import get_ids_days_levels_multiple_patients


def oncogene_scatter_plot_multiple(patients_id):
    ids, days, levels = get_ids_days_levels_multiple_patients(patients_id.split(','))
    fig = go.Figure()
    for i in range(len(days)):
        fig.add_trace(go.Scatter(x=days[i], y=levels[i], name="Patient "+ids[i]))
    fig.update_layout(
        title="Change of the oncogene level for the selected patients",
        xaxis_title="Days",
        yaxis_title="Oncogene level",
        hovermode="x",
    )
    #fig.update_traces(mode="markers+lines")
    return fig


if __name__ == "__main__":
    oncogene_scatter_plot_multiple(1)
