from dashboard.layouts.layout_patients import *
import dash
from dashboard.app import app
from dashboard.plots.oncogene_scatter_multiple import oncogene_scatter_plot_multiple
from dashboard.plots.info_table import info_table_many, info_table_single
# app.config.suppress_callback_exceptions = True
from dashboard.plots.survival_histogram import labels_count_histogram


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


# TODO this chart is static not interactive don't know to load it statically right now
@app.callback(
    dash.dependencies.Output('labels_count_histogram', 'figure'),
    [dash.dependencies.Input('which_patients_to_choose', 'value')]
)
def update_labels_count_plot(_):
    return labels_count_histogram()


# Tables
@app.callback(
    dash.dependencies.Output('info_table_many_container', 'children'),
    [dash.dependencies.Input('current-patient', 'value')])
def update_patients_info_table(patients_id):
    # print('PATIENTID', patients_id)
    return info_table_many(patients_id)


@app.callback(
    dash.dependencies.Output('patient_info_table', 'children'),
    [dash.dependencies.Input('info_table_many', 'derived_virtual_selected_rows')])
def update_patient_info_table(patients_id):
    # print('SINGLE PATIENTID', patients_id)
    # row id + 1 = patient id
    return info_table_single(patients_id[0] + 1)
