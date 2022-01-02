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
        html.Center(html.H6("Which patients should be included in the chart")),
        which_patients_to_choose,
        dbc.Row(
            dbc.Col([
                dcc.Graph(id="oncogene_scatter_plot_multiple"),
            ], md=12)
        ),
        html.Br(),
        # html.Center(html.H2("Labels count")),
        dbc.Row(
            dbc.Col([
                dcc.Graph(id="labels_count_histogram"),
                # dbc.Input(id="list_of_patients", value="0,1,2"),
            ], md=12)
        )

    ]
)

