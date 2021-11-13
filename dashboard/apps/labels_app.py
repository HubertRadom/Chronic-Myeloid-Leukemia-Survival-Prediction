from dashboard.layouts.layout_labels import *
import dash
from dashboard.app import app
from dashboard.plots.labels_count_histogram import labels_count_histogram

# app.config.suppress_callback_exceptions = True

def LabelsPage():
    layout = html.Div([
        labels_count_plot
    ])
    return layout


@app.callback(
    dash.dependencies.Output('labels_count_histogram', 'figure'),
    [dash.dependencies.Input('list_of_patients', 'value')]
)
def update_labels_count_plot(patient_id):
    return labels_count_histogram(patient_id)
