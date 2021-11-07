from dashboard.layouts.layout_patient import *
import dash
from dashboard.app import app
from dashboard.plots.oncogene_scatter import oncogene_scatter_plot

# app.config.suppress_callback_exceptions = True

def Homepage():
    layout = html.Div([
        patient_scatter_plot
    ])
    return layout


@app.callback(
    dash.dependencies.Output('oncogene_scatter_plot', 'figure'),
    [dash.dependencies.Input('current-patient', 'value')])
def update_patient_scatter_plot(patient_id):
    return oncogene_scatter_plot(patient_id)
