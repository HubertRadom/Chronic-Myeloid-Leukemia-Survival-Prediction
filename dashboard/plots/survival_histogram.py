import plotly.graph_objects as go
import pandas as pd
import plotly.express as px
from dashboard.DataLoader import get_number_of_categories_of_survival


def labels_count_histogram():
    # df = pd.read_csv("../data/Data_49.csv")
    # df = df.groupby(["response"]).count()["Patient"]

    data = get_number_of_categories_of_survival()
    fig = px.bar(data)
    fig.update_layout(
        title="Number of patient in certain categories",
        xaxis_title="Type of response",
        yaxis_title="Number of patients",
        showlegend=False)
    return fig


if __name__ == "__main__":
    fig = labels_count_histogram()
    fig.show()
