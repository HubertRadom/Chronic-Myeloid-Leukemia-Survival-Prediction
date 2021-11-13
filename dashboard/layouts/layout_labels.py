import dash_bootstrap_components as dbc
from dash import dcc
from dash import html

labels_count_plot = dbc.Container(dbc.Card(
    [
        html.Center(html.H2("Labels count")),
        dbc.Row(
            dbc.Col([
                dcc.Graph(id="labels_count_histogram"),
                dbc.Input(id="list_of_patients", value="0,1,2"),
            ], md=12)
        )
    ]
))

