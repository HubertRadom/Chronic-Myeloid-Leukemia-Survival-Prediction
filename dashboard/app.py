import dash
import dash_bootstrap_components as dbc

# This file is needed to avoid circular imports.
app = dash.Dash(__name__, external_stylesheets=[dbc.themes.UNITED, dbc.themes.BOOTSTRAP])
server = app.server
