import pandas as pd
from dash import dash_table
from dashboard.DataLoader import get_blood_data_for_patient, get_mean_test_results, get_cml, get_patient_info, get_all_vocab_description


def info_table_many(patient_id):
    cml = get_cml()
    return [dash_table.DataTable(
        id='info_table_many',
        columns=[{"name": i, "id": i} for i in cml.columns],
        data=cml.to_dict('records'),
        row_selectable='single',
        #selected_rows=[0],
        sort_action="native",
        tooltip_header= get_all_vocab_description(),
    tooltip_delay=0,
    tooltip_duration=None,
    style_table={'overflowX': 'auto'},
    )]

def info_table_single(patient_id):
    if patient_id == None:
        patient_id = 1
    data = get_patient_info(patient_id)
    return [dash_table.DataTable(
        id='blood_test_table2',
        columns=[{"name": i, "id": i} for i in data.columns],
        data=data.to_dict('records'),
        #row_selectable='single',
        tooltip_header= {
                'TestName': 'Location at Bakersfield',
                'LatestResult': 'sadsadsa',
            }
        ,
    tooltip_delay=0,
    tooltip_duration=None,
    style_table={'overflowX': 'auto'},
    )]