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
which_to_show = dcc.Dropdown(
    id="which_to_show",
    options=[{'label': column_name, 'value': column_name} for column_name in columns_names],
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
     dbc.Card(
         html.Center(html.H2("Clusters"))

     ), dbc.Row([
        dcc.Graph(id="cluster_plot")
    ])]
)
