import dash_bootstrap_components as dbc
from dash import dcc
from dash import html
from dashboard.DataLoader import get_number_of_patients, get_all_test_names

drop_down = dbc.Select(
    id="current-patient",
    options=[{'label': "Patient " + str(x), "value": x} for x in range(1, get_number_of_patients()+1)],
    value=1
)

patient_scatter_plot = dbc.Card([
                    html.Center(html.H2("One patient oncogene level")),
                    dcc.Graph(id="oncogene_scatter_plot"),
                    drop_down,
                ])

patient_labels = dbc.Card([
dbc.Badge("4", color="info", text_color="Sokal", className="le-1 w-100")
        ])



patient_blood_table = dbc.Container(dbc.Card(
    [
        html.Center(html.H2("Blood Test Table")),
        dbc.Row([
            dbc.Col([
                html.Div(id="blood_test_table_container"),
            ], md=8),
            dbc.Col([
                dbc.Select(
                    id="current_test_name",
                    options=[{'label': x, "value": x} for x in get_all_test_names()],
                    value=get_all_test_names()[0]
                ),
                dcc.Graph(id="blood_test_scatter_plot"),
            ], md=4)]
        )
    ]
))

