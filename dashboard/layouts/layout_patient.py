import dash_bootstrap_components as dbc
from dash import dcc
from dash import html

patient_scatter_plot = dbc.Container(dbc.Card(
    [
        html.Center(html.H2("Exemplary plot")),
        dbc.Row(
            dbc.Col([
                dcc.Graph(id="oncogene_scatter_plot")
            ], md=12)
        )
    ]
))

