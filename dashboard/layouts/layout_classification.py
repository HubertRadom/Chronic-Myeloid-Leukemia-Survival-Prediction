import dash_bootstrap_components as dbc
from dash import dcc
from dash import html

from dashboard.DataLoader import get_columns_name_of_patient_features

columns_names = get_columns_name_of_patient_features()
how_many_clusters = dbc.Select(
    id="how_many_clusters",
    options=[{'label': "Number of clusters: " + str(x), "value": x} for x in range(1, 4)],
    value=3
)
print('no siema')
print(how_many_clusters, how_many_clusters.value)
which_to_show = dcc.Dropdown(
    id="which_to_show",
    options=[{'label': column_name+str(how_many_clusters.value), 'value': column_name} for column_name in columns_names],
    value=columns_names[::3],
    multi=True
)
which_to_cluster = dcc.Dropdown(
    id="which_to_cluster",
    options=[{'label': column_name, 'value': column_name} for column_name in columns_names],
    value=columns_names,
    multi=True
)

clusters = dbc.Container(
    [how_many_clusters,
     which_to_show,
     which_to_cluster,
    dbc.Container([
     html.Div([
        html.H5("Age"),
        dbc.Input(id="days_to_predict", value="60", style={'width':'60px'}),
     ], style={'backgroundColor':'red', 'width':'60px', 'textAlign':'center'}),
     html.Div([
         html.H5("Elo"),
         dbc.Input(id="days_to_predict", value="60", style={'width': '60px'}),
     ], style={'backgroundColor': 'green', 'width': '60px'}),
    ], style={'display':'flex'}),
     #dbc.Input(id="days_to_predict", value="60", placeholder="age"),
     #dbc.Input(id='range', type='range', min=2, max=10, step=1, tooltip={"placement": "bottom", "always_visible": True}),
     dcc.Slider(
         id='my-slider',
         min=0,
         max=180,
         step=1,
         value=30,
         tooltip={"placement": "bottom", "always_visible": True},
     ),
     dbc.Card(
         html.Center(html.H2("Clusters"))
     ), dbc.Row([
        dcc.Graph(id="cluster_plot")
    ])]
)
