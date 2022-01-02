from sklearn.cluster import KMeans
import plotly.graph_objects as go
import plotly.express as px
from dashboard.DataLoader import *
import pandas as pd
import sklearn

pd.set_option("display.max_columns", 101)
pd.options.mode.chained_assignment = None
if __name__ == '__main__':
    cml = pd.read_csv(cml_path, sep=';')
    cml_excel_patients = pd.read_csv("../dashboard/data/Data_49.csv")
    print(cml_excel_patients)
    # data = get_cml()
    # # print(data.columns)
    # columns = list(data.columns)
    # selected_columns = columns[2:11]
    # # print(columns)
    # selected_columns.remove('FAG')
    # selected_columns.remove('Eo')
    #
    # selected_data = data[selected_columns]
    # new_row = selected_data['Ph diag'].apply(lambda x: int(str(x).strip("F")))
    # selected_data['Ph diag'] = new_row
    # print(selected_data)
    # kmeans = KMeans(n_clusters=3).fit(selected_data)
    # labels = kmeans.labels_
    # selected_data["Cluster"] = labels
    # selected_data["Cluster"] = selected_data.Cluster.apply(lambda x: str(x))
    # # print(selected_data)
    #
    # fig = px.scatter_matrix(
    #     selected_data, dimensions=selected_data.columns[::3], color="Cluster",
    #     color_discrete_sequence=["red", "green", "blue"], title="Clustered patients and their parameters.")
    # fig.show()
