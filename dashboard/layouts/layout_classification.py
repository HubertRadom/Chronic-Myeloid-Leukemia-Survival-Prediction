import dash_bootstrap_components as dbc
from dash import dcc
from dash import html

from dashboard.DataLoader import get_columns_name_of_patient_features

patient_label = dbc.Card([

    html.H2([
        dbc.Badge("Predicted Label", color="primary", className="me-1 w-100"),
        html.P("Not given", className="text-center", id= "classification_label")
    ]),

])

input_style = {'width':'10%', 'textAlign':'center'}

clusters = dbc.Container(
    [html.Center(html.H2("Classification of new patient")),
    dbc.Container([
         html.Div([
            html.H6("Age"),
            dbc.Input(id="age", value="30"),
         ], style=input_style),
         html.Div([
             html.H6("Spleen"),
             dbc.Input(id="spleen", value="1"),
         ], style=input_style),
        html.Div([
            html.H6("Plt"),
            dbc.Input(id="plt", value="255"),
        ], style=input_style),
        html.Div([
            html.H6("Baso"),
            dbc.Input(id="baso", value="17"),
        ], style=input_style),
        html.Div([
            html.H6("Blast"),
            dbc.Input(id="blast", value="2"),
        ], style=input_style),
        html.Div([
            html.H6("WBC"),
            dbc.Input(id="wbc", value="98.6"),
        ], style=input_style),
        html.Div([
            html.H6("Ph diag"),
            dbc.Input(id="phdiag", value="100"),
        ], style=input_style),
        html.Div([
            html.H6("Oncogene 1"),
            dbc.Input(id="oncogene1", value="12.94"),
        ], style=input_style),
        html.Div([
            html.H6("Oncogene 2"),
            dbc.Input(id="oncogene2", value="2.27"),
        ], style=input_style),
        html.Div([
            html.H6("Day 2"),
            dbc.Input(id="day2", value="43"),
        ], style=input_style),
    ], style={'display':'flex','marginBottom':'15px'}),
     html.Center(html.H6("How many days predict:")),
     dcc.Slider(
         id='daysPredict',
         min=0,
         max=180,
         step=1,
         value=30,
         tooltip={"placement": "bottom", "always_visible": True},
     ),
    dbc.Row([
        dcc.Graph(id="classification_plot")
    ])]
)
