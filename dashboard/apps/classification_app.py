from dashboard.layouts.layout_classification import *
import dash

from dashboard.app import app
from dashboard.plots.classification_plot import classification_plot
from dashboard.DataLoader import load_model


def ClassificationPage():
    layout = [dbc.Container([
            clusters,
            patient_label
        ])]
    return layout


@app.callback(
    dash.dependencies.Output('classification_plot', 'figure'),
    [dash.dependencies.Input('age', 'value'),
     dash.dependencies.Input('spleen', 'value'),
     dash.dependencies.Input('plt', 'value'),
     dash.dependencies.Input('baso', 'value'),
     dash.dependencies.Input('blast', 'value'),
     dash.dependencies.Input('wbc', 'value'),
     dash.dependencies.Input('phdiag', 'value'),
     dash.dependencies.Input('oncogene1', 'value'),
     dash.dependencies.Input('oncogene2', 'value'),
     dash.dependencies.Input('day2', 'value'),
     dash.dependencies.Input('daysPredict', 'value')])
def update_classification_plot(age, spleen, plt, baso, blast, wbc, phdiag, oncogene1, oncogene2, day2, daysPredict):
    return classification_plot(float(age), float(spleen), float(plt), float(baso), float(blast), float(wbc), float(phdiag), float(oncogene1), float(oncogene2), float(day2), float(daysPredict))


labels = {1:"Optimal",2:"Warning",3:"Terrible"}
model = load_model()
@app.callback(
    [
        dash.dependencies.Output('classification_label', 'children'),
     ],
    [dash.dependencies.Input('age', 'value'),
     dash.dependencies.Input('spleen', 'value'),
     dash.dependencies.Input('plt', 'value'),
     dash.dependencies.Input('baso', 'value'),
     dash.dependencies.Input('blast', 'value'),
     dash.dependencies.Input('wbc', 'value'),
     dash.dependencies.Input('phdiag', 'value'),
     dash.dependencies.Input('oncogene1', 'value'),
     dash.dependencies.Input('oncogene2', 'value')])
def update_labels(age, spleen, plt, baso, blast, wbc, phdiag, oncogene1, oncogene2):
    parameters = [[oncogene1, plt, blast, wbc, age, phdiag, oncogene2, spleen, baso]]
    label = labels[model.predict(parameters)[0]]
    return [label]