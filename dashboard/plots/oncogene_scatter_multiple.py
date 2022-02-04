import plotly.graph_objects as go
from dashboard.DataLoader import get_oncogene_levels_of_specified_patients


def oncogene_scatter_plot_multiple(patients_ids):
    patients = get_oncogene_levels_of_specified_patients(patients_ids)
    fig = go.Figure(layout_yaxis_range=[-4.2,2.2])
    for patient, patient_id in zip(patients, patients_ids):
        patient["Oncogene"]+=0.0001
        fig.add_scatter(x=patient["Days"], y=patient["Oncogene"], name=f"Patient {patient_id}")

    fig.update_traces(mode="markers+lines")
    # Add very cool range slider
    fig.update_xaxes(rangeslider_visible=True)
    fig.update_layout(
        title="Change of the oncogene level for the selected patients",
        xaxis_title="Days",
        yaxis_title="Oncogene level")
    ticktext= [0, 0.001, 0.01, 0.1, 1, 10, 100]
    tickvals = [0.0001 + i for i in ticktext]
    fig.update_yaxes(type="log", tickvals = tickvals, ticktext = ticktext)
    return fig


if __name__ == "__main__":
    fig = oncogene_scatter_plot_multiple(1)
    fig.show()
