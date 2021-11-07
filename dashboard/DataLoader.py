import json
from pathlib import Path
from pprint import pprint as pp
import pandas as pd
import numpy as np

data_path = "../dashboard/data/fake/fake_data.json"


def get_data_for_scatter_plot(patient_id):
    with open(data_path) as f:
        data = json.load(f)
    days = data["Days"][str(patient_id)]
    levels = data["Levels"][str(patient_id)]
    return days, levels


