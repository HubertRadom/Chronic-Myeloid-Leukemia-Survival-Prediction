import dash_bootstrap_components as dbc
from dash import html

about_layout = dbc.Container([dbc.Card(
    [dbc.CardHeader(html.Center(html.H1("About"))),
     dbc.CardBody(html.Center(html.P("Description of our project")))
     ])
])
