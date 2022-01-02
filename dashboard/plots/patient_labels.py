from dashboard.DataLoader import get_features_single_patient


def get_features_patient(patient_id):
    features = get_features_single_patient(patient_id)
    out = [features[column] if column in features.columns else None for column in ["response", "sokal", "hasford", "eutos"]]
    out = [o.iloc[0] if len(o) > 0 else None for o in out]
    return out
