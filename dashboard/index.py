from dash import dcc
from dash import html
from dash.dependencies import Input, Output
from dashboard.apps.about_app import About
from dashboard.apps.time_series_app import TimeSeriesApp
from dashboard.apps.patient_app import Homepage
from dashboard.apps.patients_app import PatientsPage
from dashboard.apps.labels_app import LabelsPage
from dashboard.apps.info_app import InfoPage
from dashboard.apps.cluster_app import ClusterPage
from dashboard.apps.classification_app import ClassificationPage
from dashboard.app import app
from dashboard.layouts.navbar import Navbar


# app = dash.Dash(__name__, external_stylesheets=[dbc.themes.UNITED, dbc.themes.BOOTSTRAP])
# server = app.server
# app.config.suppress_callback_exceptions = True

app.layout = html.Div([
    Navbar(),
    dcc.Location(id='url', refresh=False),
    html.Div(id='page-content')
])


@app.callback(Output('page-content', 'children'),
              [Input('url', 'pathname')])
def display_page(pathname):
    if pathname == '/time-series':
        return TimeSeriesApp()
    elif pathname == "/about":
        return About()
    elif pathname == "/patient":
        return Homepage()
    elif pathname == "/patients":
        return PatientsPage()
    elif pathname == "/labels":
        return LabelsPage()
    elif pathname == "/clusters":
        return ClusterPage()
    elif pathname == "/info":
        return InfoPage()
    elif pathname == "/classification":
        return ClassificationPage()
    else:
        return Homepage()


#DO NOT REMOVE HERKOU NEEDS THIS
server = app.server

if __name__ == '__main__':
    app.run_server(debug=True)
