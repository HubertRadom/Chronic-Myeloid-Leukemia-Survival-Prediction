import pandas as pd
from dash import dash_table
from dashboard.DataLoader import get_blood_data_for_patient, get_mean_test_results


def blood_table(patient_id):
    data_for_patient = get_blood_data_for_patient(patient_id)
    maxed_date = data_for_patient.loc[data_for_patient.reset_index().groupby(['TestName'])['Date'].idxmax()]
    stats = data_for_patient.groupby(by="TestName")["TestResult"].agg(['min','max','mean']).reset_index()
    maxed_date.drop(columns=["PatientId", "Date"], inplace=True)
    result = pd.merge(maxed_date,stats, how="inner", on="TestName")
    result.rename(columns={"TestResult": "LatestResult"}, inplace=True)
    mean_tests = get_mean_test_results()
    result = pd.merge(result, mean_tests, on="TestName", how="inner")
    result.rename(columns={"TestResult": "MeanTestResultForAllPatients"}, inplace=True)
    return [dash_table.DataTable(
        id='blood_test_table',
        columns=[{"name": i, "id": i} for i in result.columns],
        data=result.to_dict('records'),
        row_selectable='single',
        tooltip_header= {
                'TestName': 'Location at Bakersfield',
                'LatestResult': 'sadsadsa',
            }
        ,
    tooltip_delay=0,
    tooltip_duration=None
    )]
