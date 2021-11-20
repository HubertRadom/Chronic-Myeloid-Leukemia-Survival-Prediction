import dash_bootstrap_components as dbc
from dash import dcc
from dash import html
from dashboard.DataLoader import get_number_of_patients

drop_down = dbc.Select(
    id="current-patient",
    options=[{'label': "Patient " + str(x), "value": x} for x in range(get_number_of_patients())],
    value=1
)

patient_scatter_plot = dbc.Container(dbc.Card(
    [
        html.Center(html.H2("One patient oncogene level")),
        dbc.Row(
            dbc.Col([
                dcc.Graph(id="oncogene_scatter_plot"),
                drop_down,
            ], md=12)
        )
    ]
))

