# import dash_bootstrap_components as dbc
# from dash import dcc
# from dash import html
# from dashboard.DataLoader import get_number_of_patients, get_all_test_names
#
# drop_down = dbc.Select(
#     id="current-patient",
#     options=[{'label': "Patient " + str(x), "value": x} for x in range(1, get_number_of_patients()+1)],
#     value=2
# )
#
# info_tables = dbc.Container([dbc.Card(
#     [
#         html.Center(html.H2("Patients Info Table")),
#         dbc.Row([
#             dbc.Col([
#                 html.Div(id="info_table_many_container"),
#                 drop_down,
#             ], md=14)
#         ])
#     ]
# ), dbc.Card(
#     [
#         html.Center(html.H2("Patient Info Table")),
#         dbc.Row([
#             dbc.Col([
#                 html.Div(id="patient_info_table"),
#                 #drop_down,
#             ], md=14)
#         ])
#     ]
# )])
