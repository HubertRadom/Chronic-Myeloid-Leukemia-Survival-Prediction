import json
import pandas as pd
from joblib import load

data_path = "../dashboard/data/fake/fake_data.json"
blood_data_path = "../dashboard/data/fake/fake_blood.csv"
vocab_path = "../dashboard/data/vocab.csv"
cml_path = "../dashboard/data/cml_pseudonimizowane.csv"
cml_excel_path = "../dashboard/data/cml_pseudonimizowane_8-11-21.xlsx"
patients_49_path = "../dashboard/data/Data_49.csv"
model_path = "../models/first-tree.joblib"


def load_new_labels():
    with open("../dashboard/data/new_labels.json", "r") as outfile:
        new_labels = json.load(outfile)
    return new_labels


def save_new_labels(data):
    with open("../dashboard/data/new_labels.json", "w+") as outfile:
        json.dump(data, outfile)


def load_patients_features():
    return pd.read_csv("../dashboard/data/General_Information_101.csv")


# TODO NOT OPTIMAL SHOULD BE READ FROM JSON!!!!!
def get_columns_name_of_patient_features():
    return list(pd.read_csv("../dashboard/data/General_Information_101.csv").columns)[2:11]


def load_patients_oncogene():
    return pd.read_csv("../dashboard/data/Oncogene_Level_101.csv")


def get_number_of_categories_of_survival():
    df = load_patients_features()
    return df.groupby(["response"]).count()["Patient"]


def get_oncogene_levels_of_specified_patients(patients_ids=[1, 2, 3]):
    oncogene_data = load_patients_oncogene()
    oncogene_data.sort_values("Date", inplace=True)
    oncogene_data["Date"] = pd.to_datetime(oncogene_data["Date"])
    min_date = pd.DataFrame(oncogene_data.groupby("Patient")["Date"].min())
    oncogene_days = pd.merge(oncogene_data, min_date, how='inner', on="Patient", suffixes=("", "_min"))
    oncogene_days["Days"] = (oncogene_days["Date"] - oncogene_days["Date_min"]).dt.days
    oncogene_days.drop(columns=["Date", "Date_min"], inplace=True)
    patients = []
    for patient_id in patients_ids:
        patients.append(oncogene_days.loc[oncogene_days['Patient'] == patient_id])
    return patients


def get_data_for_table(how_many_columns_to_return):
    df = load_patients_features()
    columns = list(df.columns)
    return df[columns[:how_many_columns_to_return]]


def get_number_of_patients():
    df = load_patients_features()
    return len(df)


def get_days_levels_single_patient(patient_id):
    df = load_patients_oncogene()
    df.sort_values("Date", inplace=True)
    # Uncomment if we want Days instead of date
    # df["Date"] = pd.to_datetime(df["Date"])
    # min_date = pd.DataFrame(df.groupby("Patient")["Date"].min())
    # df_days = pd.merge(df, min_date, how='inner', on="Patient", suffixes=("", "_min"))
    # df_days["Days"] = (df_days["Date"] - df_days["Date_min"]).dt.days
    # df_days.drop(columns=["Date", "Date_min"], inplace=True)
    return df.loc[df["Patient"] == patient_id, "Date"], df.loc[df["Patient"] == patient_id, "Oncogene"]


def get_features_single_patient(patient_id):
    df = load_patients_features()
    return df.loc[df["Patient"] == patient_id]


# def get_ids_days_levels_multiple_patients(patients_id):
#     # fake data
#     # with open(data_path) as f:
#     #     data = json.load(f)
#     ids = []
#     days = []
#     levels = []
#     # for patient_id in patients_id:
#     #     if str(patient_id) in data["Days"]:
#     #         ids.append(patient_id)
#     #         days.append(data["Days"][str(patient_id)])
#     #         levels.append(data["Levels"][str(patient_id)])
#
#     N = get_number_of_patients()
#     for patient_id in patients_id:
#         try:
#             if int(patient_id) > 0 and int(patient_id) <= N:
#                 patient_info = pd.read_excel(cml_excel_path, sheet_name=str(patient_id))
#                 ids.append(patient_id)
#                 days.append(patient_info.iloc[:, -2])
#                 levels.append(patient_info.iloc[:, -1])
#         except Exception as err:
#             print(err)
#     return ids, days, levels


# def get_labels():
#     with open(data_path) as f:
#         data = json.load(f)
#     return [value for value in data["Label"].values()]


blood_data = pd.read_csv(blood_data_path)
blood_data.Date = pd.to_datetime(blood_data.Date)


def get_blood_data_for_patient(patient_id):
    # return blood_data[blood_data.PatientId == patient_id]
    return blood_data[blood_data.PatientId == 0]  # TODO change when we have more data


def get_mean_test_results():
    return blood_data.groupby(["PatientId", "TestName"])["TestResult"].mean().reset_index().groupby("TestName")[
        "TestResult"].mean().reset_index()


def get_blood_test_single_patient(patient_id, test_name):
    data = blood_data[(blood_data.PatientId == patient_id) & (blood_data.TestName == test_name)]
    return data["Date"], data["TestResult"]


def get_all_test_names():
    return blood_data["TestName"].unique().tolist()


vocab = pd.read_csv(vocab_path)


def get_vocab_description(column_name):
    return vocab[vocab['Nazwa kolumny w arkuszu'] == column_name]['Opis']


def get_all_vocab_description():
    return pd.Series(vocab['Opis'].values, index=vocab['Nazwa kolumny w arkuszu']).to_dict()


cml = pd.read_csv(cml_path, sep=';')
cml_excel_patients = pd.read_excel(cml_excel_path, sheet_name="CML pseudonim")


def get_cml():
    return cml_excel_patients


def get_patient_info(patient_id):
    patient_info = pd.read_excel(cml_excel_path, sheet_name=str(patient_id))
    # don't return last two columns that is oncogene level measure and date of measure
    return patient_info.iloc[:, :-2]


COLUMNS_FOR_MODEL = [
    'Plt [10^9/L]',
    'Baso',
    'Blast',
    'spleen',
    'WBC',
    'Oncogene_2',
    'Oncogene_1',
    'age when diagnosed',
    'Ph diag']


def load_model():
    model = load(model_path)
    return model


def get_data_for_model(patient_id):
    df = pd.read_csv("../dashboard/data/for_model.csv")
    # print(df)
    return df.loc[df['Patient'] == patient_id, COLUMNS_FOR_MODEL]
