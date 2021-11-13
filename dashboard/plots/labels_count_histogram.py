import plotly.graph_objects as go

from dashboard.DataLoader import get_labels


def labels_count_histogram(patient_id):
    labels = get_labels()
    fig = go.Figure(data=go.Histogram(x=labels))
    return fig


if __name__ == "__main__":
    labels_count_histogram(1)
