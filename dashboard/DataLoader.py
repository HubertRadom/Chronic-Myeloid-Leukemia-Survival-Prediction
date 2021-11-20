import json

data_path = "../dashboard/data/fake/fake_data.json"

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


