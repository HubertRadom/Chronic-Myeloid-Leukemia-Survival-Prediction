import dash_bootstrap_components as dbc
from dash import dcc
from dash import html

patients_scatter_plot_multiple = dbc.Container(dbc.Card(
    [
        html.Center(html.H2("Multiple patients oncogene level")),
        dbc.Row(
            dbc.Col([
                dcc.Graph(id="oncogene_scatter_plot_multiple"),
                dbc.Input(id="list_of_patients", value="0,1,2")
            ], md=12)
        )
    ]
))

