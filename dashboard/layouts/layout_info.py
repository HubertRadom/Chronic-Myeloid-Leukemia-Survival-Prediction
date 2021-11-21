import dash_bootstrap_components as dbc
from dash import dcc
from dash import html
from dashboard.DataLoader import get_number_of_patients, get_all_test_names

drop_down = dbc.Select(
    id="current-patient",
    options=[{'label': "Patient " + str(x), "value": x} for x in range(get_number_of_patients())],
    value=2
)

patients_info_table = dbc.Container(dbc.Card(
    [
        html.Center(html.H2("Patients Info Table")),
        dbc.Row([
            dbc.Col([
                html.Div(id="patients_info_table"),
                drop_down,
            ], md=14)
        ])
    ]
))

patient_info_table = dbc.Container(dbc.Card(
    [
        html.Center(html.H2("Patient Info Table")),
        dbc.Row([
            dbc.Col([
                html.Div(id="patient_info_table"),
                drop_down,
            ], md=14)
        ])
    ]
))
