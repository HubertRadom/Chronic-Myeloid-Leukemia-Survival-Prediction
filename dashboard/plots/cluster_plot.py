import numpy as np
from sklearn.cluster import KMeans
import plotly.graph_objects as go
import plotly.express as px
from dashboard.DataLoader import *
import pandas as pd
from sklearn.impute import KNNImputer
from sklearn.preprocessing import MinMaxScaler
import sklearn

pd.set_option("display.max_columns", 101)

pd.options.mode.chained_assignment = None


def clean_ph_diag(ph_diag):
    # 97F = 97, nan = nan
    try:
        return int(str(ph_diag).strip("F"))
    except ValueError:
        return np.nan

# TODO One problem some elements repeat themselves in hover_name, dont know yet how to prevent it
def cluster_plot(how_many_clusters, which_to_show, which_to_cluster):
    # print("IN cluster plot")

    # Getting data
    data = load_patients_features()

    # Selecting columns that make sense
    columns = list(data.columns)
    selected_columns = columns[2:11]
    data_for_chart = data[selected_columns]

    selected_data_df = data[which_to_cluster]

    # Removing columns that have more than 25% nans
    thresh_percentage = 25.0  # Like N %
    min_count = int(((100 - thresh_percentage) / 100) * selected_data_df.shape[0] + 1)
    selected_data_df = selected_data_df.dropna(axis=1, thresh=min_count)

    # Some columns need data cleaning
    if 'Ph diag' in which_to_cluster: #!!! important cant clean columns that are not selected for clustering
        # print("Ph diag in")
        selected_data_df['Ph diag'] = selected_data_df['Ph diag'].apply(clean_ph_diag)

    # Normalizing data
    min_max_scaler = MinMaxScaler()
    normalized_selected_data_df = pd.DataFrame(min_max_scaler.fit_transform(selected_data_df),
                                               columns=selected_data_df.columns)

    # Imputing missing NA values
    knn_imputer = KNNImputer(n_neighbors=3)
    normalized_selected_data_df = pd.DataFrame(knn_imputer.fit_transform(normalized_selected_data_df),
                                               columns=normalized_selected_data_df.columns)

    # Clusterization based on normalized data
    kmeans = KMeans(n_clusters=how_many_clusters).fit(normalized_selected_data_df)
    labels = kmeans.labels_

    # Charting the data on not normalized data, so it can be interpretable
    data_for_chart["Cluster"] = labels
    data_for_chart["Cluster"] = data_for_chart["Cluster"].apply(lambda x: str(x))
    fig = px.scatter_matrix(
        data_for_chart,
        dimensions=which_to_show,
        color="Cluster",
        color_discrete_sequence=["red", "green", "blue"],
        title="Clustered patients and their parameters.",
        hover_data=data_for_chart.columns,
        height=1000)

    return fig


if __name__ == '__main__':
    fig = cluster_plot()
    fig.show()
