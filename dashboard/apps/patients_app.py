from dashboard.layouts.layout_patients import *
import dash
from dashboard.app import app
from dashboard.plots.oncogene_scatter_multiple import oncogene_scatter_plot_multiple


# app.config.suppress_callback_exceptions = True

def PatientsPage():
    layout = html.Div([
        patients
    ])
    return layout


@app.callback(
    dash.dependencies.Output('oncogene_scatter_plot_multiple', 'figure'),
    [dash.dependencies.Input('which_patients_to_choose', 'value')])
def update_patient_scatter_plot(patients_id):
    return oncogene_scatter_plot_multiple(patients_id)
