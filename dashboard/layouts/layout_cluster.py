import dash_bootstrap_components as dbc
from dash import dcc
from dash import html

from dashboard.DataLoader import get_columns_name_of_patient_features

columns_names = get_columns_name_of_patient_features()

# Drop down menu with number of clusters

# how_many_clusters = dbc.Select(
#     id="how_many_clusters",
#     options=[{'label': "Number of clusters: " + str(x), "value": x} for x in range(1, 4)],
#     value=3
# )

how_many_clusters = dcc.Slider(
    id="how_many_clusters",
    min=1,
    max=4,
    step=None,
    marks={x: str(x) for x in range(1, 5)},
    value=2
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
    [html.Center(html.H2("Cluster of patients")),
     html.Br(),
     html.Center(html.H6("Number of clusters:")),
     how_many_clusters,
     html.Center(html.H6("Which patient features should be charted:")),
     which_to_show,
     html.Center(html.H6("By which patient features should they be clustered:")),
     which_to_cluster,
     dbc.Row(
         [
             dbc.Col([
                 dcc.Graph(id="cluster_plot")
             ])
         ])]

    #  dbc.Card(
    #
    #  ), dbc.Row([
    #
    # ])]
)
