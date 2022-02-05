# from dashboard.layouts.layout_info import *
# import dash
# from dashboard.app import app
# from dashboard.plots.info_table import info_table_many, info_table_single
#
# # app.config.suppress_callback_exceptions = True
#
# def InfoPage():
#     layout = html.Div([
#         info_tables
#     ])
#     return layout
#
#
# # @app.callback(
# #     dash.dependencies.Output('info_table_many_container', 'children'),
# #     [dash.dependencies.Input('current-patient', 'value')])
# # def update_patients_info_table(patients_id):
# #     print('PATIENTID',patients_id)
# #     return info_table_many(patients_id)
# #
# # @app.callback(
# #     dash.dependencies.Output('patient_info_table', 'children'),
# #     [dash.dependencies.Input('info_table_many', 'derived_virtual_selected_rows')])
# # def update_patient_info_table(patients_id):
# #     print('SINGLE PATIENTID',patients_id)
# #     # row id + 1 = patient id
# #     return info_table_single(patients_id[0]+1)
