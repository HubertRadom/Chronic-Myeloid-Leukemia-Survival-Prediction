import dash_bootstrap_components as dbc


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
                            [dbc.NavItem(dbc.NavLink("Patient", href="/home")),
                             dbc.NavItem(dbc.NavLink("Patients", href="/patients")),
                             dbc.NavItem(dbc.NavLink("Labels", href="/labels")),
                             dbc.NavItem(dbc.NavLink("Clusters", href="/clusters")),
                             dbc.NavItem(dbc.NavLink("Info", href="/info")),
                             dbc.NavItem(dbc.NavLink("Time series", href="/time-series")),
                             dbc.NavItem(dbc.NavLink("About", href="/about")),
                             dbc.NavItem(dbc.NavLink("Classification", href="/classification"))],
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
