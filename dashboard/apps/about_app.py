import dash_bootstrap_components as dbc
from dash import html

def About():
    layout = html.Div([
        dbc.Container(dbc.Card([
            html.H1("About"),
            html.Center(dbc.Card(html.P("Description of our project"
                                        )))
        ]))
    ])
    return layout
