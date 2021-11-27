import json
import pandas as pd

data_path = "../dashboard/data/fake/fake_data.json"
blood_data_path = "../dashboard/data/fake/fake_blood.csv"
vocab_path = "../dashboard/data/vocab.csv"
cml_path = "../dashboard/data/cml_pseudonimizowane.csv"
cml_excel_path = "../dashboard/data/cml_pseudonimizowane_8-11-21.xlsx"

def get_number_of_patients():
    with open(data_path) as f:
        data = json.load(f)
    return len(data['Id'])

def get_days_levels_single_patient(patient_id):
    with open(data_path) as f:
        data = json.load(f)
    days = data["Days"][str(patient_id)]
    levels = data["Levels"][str(patient_id)]
    return days, levels

def get_ids_days_levels_multiple_patients(patients_id):
    with open(data_path) as f:
        data = json.load(f)
    ids = []
    days = []
    levels = []
    for patient_id in patients_id:
        if str(patient_id) in data["Days"]:
            ids.append(patient_id)
            days.append(data["Days"][str(patient_id)])
            levels.append(data["Levels"][str(patient_id)])
    return ids, days, levels

def get_labels():
    with open(data_path) as f:
        data = json.load(f)
    #low = sum(value == "LOW" for value in data["Label"].values())
    #middle = sum(value == "MIDDLE" for value in data["Label"].values())
    #high = sum(value == "HIGH" for value in data["Label"].values())
    return [value for value in data["Label"].values()]
    #return [low, middle, high]

blood_data = pd.read_csv(blood_data_path)
blood_data.Date = pd.to_datetime(blood_data.Date)


def get_blood_data_for_patient(patient_id):
    #return blood_data[blood_data.PatientId == patient_id]
    return blood_data[blood_data.PatientId == 0]#TODO change when we have more data


def get_mean_test_results():
    return blood_data.groupby(["PatientId", "TestName"])["TestResult"].mean().reset_index().groupby("TestName")["TestResult"].mean().reset_index()


def get_blood_test_single_patient(patient_id, test_name):
    data = blood_data[(blood_data.PatientId == patient_id) & (blood_data.TestName == test_name)]
    return data["Date"], data["TestResult"]


def get_all_test_names():
    return  blood_data["TestName"].unique().tolist()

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
    #patient_info = pd.read_csv("../dashboard/data/patients/patient" + str(patient_id) + ".csv", sep=';')
    patient_info = pd.read_excel(cml_excel_path, sheet_name=str(patient_id))
    return patient_info
