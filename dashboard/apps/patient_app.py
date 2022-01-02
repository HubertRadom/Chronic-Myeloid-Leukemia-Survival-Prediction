from dashboard.layouts.layout_patient import *
import dash
from dashboard.app import app
from dashboard.plots.oncogene_scatter import oncogene_scatter_plot
from dashboard.plots.blood_table import blood_table
from dashboard.plots.blood_test_scatter import blood_test_scatter

# app.config.suppress_callback_exceptions = True

def Homepage():
    layout = [dbc.Container([
        dbc.Row([
            dbc.Col([
                patient_scatter_plot
            ], md = 10),
            dbc.Col([
                patient_labels
            ], md = 2)
        ])
        ])]
    return layout


@app.callback(
    dash.dependencies.Output('oncogene_scatter_plot', 'figure'),
    [dash.dependencies.Input('current-patient', 'value')])
def update_patient_scatter_plot(patient_id):
    return oncogene_scatter_plot(patient_id)


# @app.callback(
#     dash.dependencies.Output('blood_test_table_container', 'children'),
#     [dash.dependencies.Input('current-patient', 'value')])
# def update_patient_blood_table(patient_id):
#     return blood_table(patient_id)


# @app.callback(
#     dash.dependencies.Output('blood_test_scatter_plot', 'figure'),
#     [dash.dependencies.Input('current-patient', 'value'),
#      dash.dependencies.Input('current_test_name', 'value')])
# def update_patient_blood_test_scatter(patient_id, test_name):
#     return blood_test_scatter(0,test_name)#TODO blood_test_scatter(0,test_name)
