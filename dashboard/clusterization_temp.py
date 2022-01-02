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


if __name__ == '__main__':
    # Getting data
    data = load_patients_features()

    # Selecting columns that make sense
    columns = list(data.columns)
    selected_columns = columns[2:11]
    selected_data_df = data[selected_columns]

    # Removing columns that have more than 25% nans
    thresh_percentage = 25.0  # Like N %
    min_count = int(((100 - thresh_percentage) / 100) * selected_data_df.shape[0] + 1)
    selected_data_df = selected_data_df.dropna(axis=1, thresh=min_count)

    # Some columns need data cleaning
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
    kmeans = KMeans(n_clusters=3).fit(normalized_selected_data_df)
    labels = kmeans.labels_

    # Charting the data on not normalized data, so it can be interpretable
    selected_data_df["Cluster"] = labels
    selected_data_df["Cluster"] = selected_data_df["Cluster"].apply(lambda x: str(x))
    fig = px.scatter_matrix(
        selected_data_df, dimensions=selected_data_df.columns[::3], color="Cluster",
        color_discrete_sequence=["red", "green", "blue"], title="Clustered patients and their parameters.")
    fig.show()
