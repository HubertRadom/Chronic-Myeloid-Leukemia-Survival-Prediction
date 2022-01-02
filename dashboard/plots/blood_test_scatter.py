import plotly.graph_objects as go

from dashboard.DataLoader import get_blood_test_single_patient


def blood_test_scatter(patient_id, test_name):
    dates, test_results = get_blood_test_single_patient(patient_id, test_name)
    # print("----------------------------------")
    # print(dates)
    # print(test_results)
    # print(patient_id, test_name)
    fig = go.Figure(data=go.Scatter(x=dates, y=test_results))
    return fig
