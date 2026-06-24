from dash import html
from .constants import COLOR_SCHEME
def create_header():
    return html.Header(
        style={
            'background': f'linear-gradient(135deg, {COLOR_SCHEME["primary"]}, {COLOR_SCHEME["secondary"]})',
            'color': 'white',
            'padding': '1.5rem 2rem',
            'marginBottom': '30px',
            'borderRadius': '0 0 10px 10px'
        },
        children=[
            html.Div(
                style={
                    'display': 'flex',
                    'alignItems': 'center',
                    'justifyContent': 'space-between',
                    'maxWidth': '1200px',
                    'margin': '0 auto'
                },
                children=[
                    html.Div(
                        style={'display': 'flex', 'alignItems': 'center', 'gap': '12px'},
                        children=[
                            html.I(className="fas fa-lungs fa-2x"),
                            html.H1("RAD.AI", style={'fontWeight': '600'})
                        ]
                    ),
                    html.H2(
                        "Chest X-ray Diagnostic Assistant",
                        style={
                            'fontWeight': '500',
                            'fontSize': '1.25rem',
                            'opacity': '0.9'
                        }
                    )
                ]
            )
        ]
    )