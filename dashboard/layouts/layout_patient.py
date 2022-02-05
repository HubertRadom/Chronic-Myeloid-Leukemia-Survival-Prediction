import dash_bootstrap_components as dbc
from dash import dcc
from dash import html
from dashboard.DataLoader import get_number_of_patients, get_all_test_names

drop_down = dbc.Select(
    id="current-patient",
    options=[{'label': "Patient " + str(x), "value": x} for x in range(1, get_number_of_patients() + 1)],
    value=1
)


def return_input_section(value="Optimal", input_value="Insert description here"):
    select_true_label_manual = dcc.Dropdown(
        options=[{'label': x, "value": x} for x in ['Optimal', 'Terrible', 'Warning', 'Same-as-label']],
        placeholder="Select correct label",
        id='select_true_label_manual',
        searchable=False,
        value=value)
    additional_input = dcc.Input(
        id="additional-input",
        type="text",
        placeholder="Write additional notes here",
        value=input_value,
    )
    return dbc.Row([select_true_label_manual, additional_input], id="input-row")


patient_scatter_plot = dbc.Card([
    html.Center(html.H2("One patient oncogene level")),
    dcc.Graph(id="oncogene_scatter_plot"),
    drop_down,
])

patient_labels = dbc.Card([

    html.H2([
        dbc.Badge("True Label", color="primary", className="me-1 w-100"),
        html.P("Not given", className="text-center", id="true_label")
    ]),
    html.H2([
        dbc.Badge("Prediction", color="primary", className="me-1 w-100"),
        html.P("Not given", className="text-center", id="prediction_label")
    ]),
    html.H2([
        dbc.Badge("Sokal", color="primary", className="me-1 w-100"),
        html.P("Not given", className="text-center", id="sokal_label")
    ]),
    html.H2([
        dbc.Badge("Hasford", color="primary", className="me-1 w-100"),
        html.P("Not given", className="text-center", id="hasford_label")
    ]),
    html.H2([
        dbc.Badge("Eutos", color="primary", className="me-1 w-100"),
        html.P("Not given", className="text-center", id="eutos_label")
    ])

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
        ),
        # dbc.Row([select_true_label_manual
        #          ])
    ]
))
