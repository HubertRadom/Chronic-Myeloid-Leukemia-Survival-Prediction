import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from dash import html

def classification_plot(age, spleen, plt, baso, blast, wbc, phdiag, oncogene1, oncogene2, day2, daysPredict):
    #print(age, spleen, plt, baso, blast, wbc, phdiag, oncogene1, oncogene2, day2, daysPredict)
    days = [0, day2]
    levels = [oncogene1, oncogene2]
    levels = np.array(levels) +0.0001#hack for log scale
    fig = go.Figure(data=go.Scatter(x=days, y=levels))
    fig.add_scatter(x=[day2,day2+daysPredict],y=[oncogene2,oncogene2-1])
    fig.update_layout(
        title="Prediction of the oncogene level for the custom patient",
        xaxis_title="Days",
        yaxis_title="Oncogene level",
        hovermode="x",
        showlegend=False
    )
    fig.update_yaxes(type="log")
    return fig


if __name__ == '__main__':
    fig = cluster_plot()
    fig.show()
