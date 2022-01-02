import dash_bootstrap_components as dbc
from dash import dcc
from dash import html

which_patients_to_choose = dcc.Dropdown(
    id="which_patients_to_choose",
    options=[{'label': column_name, 'value': column_name} for column_name in range(1, 49)],
    value=[1, 2, 3, 4, 5, 6],
    multi=True
)

patients = dbc.Container(
    [
        which_patients_to_choose,
        dbc.Row(
            dbc.Col([
                dcc.Graph(id="oncogene_scatter_plot_multiple"),
            ], md=12)
        )
    ]
)
