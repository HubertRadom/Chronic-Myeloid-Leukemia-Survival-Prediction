import dash_bootstrap_components as dbc
from dash import html

# todo change to dcc.Dropdown adding real patients
drop_down = dbc.Select(
    id="current-patient",
    options=[{'label': "Patient " + str(x), "value": x} for x in range(5)],
    value=1
)


def Navbar():
    navbar = dbc.Navbar(
        dbc.Container(
            [
                # html.Img(src="https://i.ibb.co/gy1gVky/logo.png", height="80px"),  # Example logo
                dbc.NavbarBrand("\t Patient Analyser", href="/home"),
                dbc.NavbarToggler(),
                dbc.Collapse(
                    [
                        dbc.Nav(
                            [drop_down,
                             dbc.NavItem(dbc.NavLink("Patient", href="/home")),
                             dbc.NavItem(dbc.NavLink("Time series", href="/time-series")),
                             dbc.NavItem(dbc.NavLink("About", href="/about"))],
                            className="ml-auto", navbar=True
                        )],
                    navbar=True,
                ),
            ]
        ),
        className="mb-5",
        sticky="top"
    )
    return navbar
