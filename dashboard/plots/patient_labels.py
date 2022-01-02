import numpy as np

from dashboard.DataLoader import get_features_single_patient, load_model, get_data_for_model



def get_features_patient(patient_id):
    features = get_features_single_patient(patient_id)
    out = [features[column] if column in features.columns else None for column in ["response", "sokal", "hasford", "eutos"]]
    out = [o.iloc[0] if len(o) > 0 else None for o in out]

    model = load_model()
    pred = int(model.predict(np.array(get_data_for_model(patient_id)))[0])
    pred = ['Optimal', 'Terrible', 'Warning'][pred]
    out.append(pred)
    return out
