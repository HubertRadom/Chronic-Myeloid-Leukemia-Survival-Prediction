from dashboard.layouts.layout_classification import *
import dash

from dashboard.app import app
from dashboard.plots.cluster_plot import cluster_plot


# app.config.suppress_callback_exceptions = True

def ClassificationPage():
    layout = html.Div([
        clusters
    ])
    return layout


@app.callback(
    dash.dependencies.Output('cluster_plots', 'figure'),
    [dash.dependencies.Input('how_many_clusters', 'value'),
     dash.dependencies.Input('which_to_show', 'value'),
     dash.dependencies.Input('which_to_cluster', 'value')])
def update_cluster_plot(how_many_clusters, which_to_show, which_to_cluster):
    # print(how_many_clusters, which_to_show, which_to_cluster)
    return cluster_plot(int(how_many_clusters), which_to_show, which_to_cluster)


