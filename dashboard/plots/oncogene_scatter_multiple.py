import plotly.graph_objects as go
from dashboard.DataLoader import get_oncogene_levels_of_specified_patients


def oncogene_scatter_plot_multiple(patients_ids):
    # df = pd.read_csv("../data/Oncogene_levels_49.csv")
    patients = get_oncogene_levels_of_specified_patients(patients_ids)

    fig = go.Figure()
    for patient, patient_id in zip(patients, patients_ids):
        fig.add_scatter(x=patient["Date"], y=patient["Oncogene"], name=f"Patient {patient_id}")

    fig.update_traces(mode="markers+lines")
    # Add very cool range slider
    fig.update_xaxes(rangeslider_visible=True)
    fig.update_yaxes(type="log")
    fig.update_layout(
        title="Change of the oncogene level for the selected patients",
        xaxis_title="Date",
        yaxis_title="Oncogene level")
    return fig


if __name__ == "__main__":
    fig = oncogene_scatter_plot_multiple(1)
    fig.show()
