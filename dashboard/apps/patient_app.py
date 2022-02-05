import numpy as np

from dashboard.DataLoader import load_new_labels, save_new_labels
from dashboard.layouts.layout_patient import *
import dash
from dashboard.app import app
from dashboard.plots.oncogene_scatter import oncogene_scatter_plot
from dashboard.plots.patient_labels import get_features_patient
from dashboard.plots.blood_table import blood_table
from dashboard.plots.blood_test_scatter import blood_test_scatter


# app.config.suppress_callback_exceptions = True

def Homepage():
    layout = [dbc.Container([
        dbc.Row([
            dbc.Col([
                patient_scatter_plot
            ], md=10),
            dbc.Col([
                patient_labels
            ], md=2)
        ]),
        html.Br(),
        html.Center(html.H6("Select correct label")),
        return_input_section(),
        html.Br(), html.Br(), html.Br(), html.Br(), html.Br(), html.Br(), html.Br(), html.Br(), html.Br(),   # TODO this is bad
        html.P(id='placeholder-xdxd') # invisible
        # TODO this is bad
    ])]
    return layout


@app.callback(
    dash.dependencies.Output('oncogene_scatter_plot', 'figure'),
    [dash.dependencies.Input('current-patient', 'value')])
def update_patient_scatter_plot(patient_id):
    return oncogene_scatter_plot(int(patient_id))


@app.callback(
    [
        dash.dependencies.Output('true_label', 'children'),
        dash.dependencies.Output('sokal_label', 'children'),
        dash.dependencies.Output('hasford_label', 'children'),
        dash.dependencies.Output('eutos_label', 'children'),
        dash.dependencies.Output('prediction_label', 'children')
    ],
    [dash.dependencies.Input('current-patient', 'value')])
def update_labels(patient_id):
    patient_id = int(patient_id)
    labels = get_features_patient(patient_id)
    return [l if l and (isinstance(l, str) or l > -1) else "Not Given" for l in labels]


# @app.callback(
#     dash.dependencies.Output('input-row', 'children'),
#     [dash.dependencies.Input('current-patient', 'value')])
# def update_input_row(patient_id):
#     patient_id = int(patient_id)
#     new_labels = load_new_labels()
#     try:
#         new_labels_one_patient = new_labels[patient_id]
#         if new_labels_one_patient['notes'] != "":
#             return return_input_section(value=new_labels_one_patient['label'],
#                                         input_value=new_labels_one_patient['notes'])
#         else:
#             return return_input_section(value=new_labels_one_patient['label'],
#                                         input_value=f"Additional information about patient of id: {patient_id}")
#     except KeyError:
#         new_labels_one_patient = {'label': 'Same-as-label', 'notes': ""}
#         new_labels[patient_id] = new_labels_one_patient
#         save_new_labels(new_labels)
#         return return_input_section(value="Same-as-label",
#                                     input_value=f"Additional information about patient of id: {patient_id}")
#
#
# @app.callback(
#     dash.dependencies.Output('placeholder-xdxd', 'children'),
#     [dash.dependencies.Input('current-patient', 'value'),
#      dash.dependencies.Input('select_true_label_manual', 'value'),
#      dash.dependencies.Input('additional-input', 'value')]
# )
# def update_input_row(patient_id, new_label, additional_input):
#     patient_id = int(patient_id)
#     new_labels = load_new_labels()
#     try:
#         new_labels_one_patient = new_labels[patient_id]
#         new_labels_one_patient['label'] = new_label
#         new_labels_one_patient['notes'] = additional_input
#         new_labels[patient_id] = new_labels_one_patient
#     except KeyError:
#         new_labels_one_patient = {'label': new_label, 'notes': additional_input}
#         new_labels[patient_id] = new_labels_one_patient
#
#     save_new_labels(new_labels)
    #
    # return return_input_section(value=new_label,
    #                             input_value=additional_input)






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
