from dash import html
from dashboard.layouts.layout_app import about_layout


def About():
    layout = html.Div([
        about_layout
    ])
    return layout
