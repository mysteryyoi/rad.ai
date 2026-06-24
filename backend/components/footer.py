from dash import html
from .constants import COLOR_SCHEME

def create_footer():
    return html.Footer(
        style={
            'backgroundColor': COLOR_SCHEME['primary'],
            'color': 'white',
            'padding': '2rem',
            'marginTop': '3rem',
            'borderTop': f'1px solid {COLOR_SCHEME["secondary"]}'
        },
        children=[
            html.Div(
                style={
                    'maxWidth': '1200px',
                    'margin': '0 auto',
                    'display': 'grid',
                    'gridTemplateColumns': 'repeat(auto-fit, minmax(250px, 1fr))',
                    'gap': '2rem'
                },
                children=[
                    # Company Info Column
                    html.Div(
                        children=[
                            html.H4(
                                children=[  # Only specify children here
                                    html.I(className="fas fa-lungs"),
                                    html.Span("RAD.AI")
                                ],
                                style={
                                    'marginBottom': '1rem',
                                    'display': 'flex',
                                    'alignItems': 'center',
                                    'gap': '10px'
                                }
                            ),
                            html.P(
                                "Advanced AI-powered diagnostic assistance for radiology professionals.",
                                style={'opacity': '0.8', 'marginBottom': '1rem'}
                            ),
                            html.Div(
                                className="social-links",
                                children=[
                                    html.A(
                                        html.I(className="fab fa-twitter"),
                                        href="#",
                                        style={'color': 'white', 'marginRight': '15px'}
                                    ),
                                    html.A(
                                        html.I(className="fab fa-linkedin"),
                                        href="#",
                                        style={'color': 'white', 'marginRight': '15px'}
                                    ),
                                    html.A(
                                        html.I(className="fab fa-github"),
                                        href="#",
                                        style={'color': 'white'}
                                    )
                                ]
                            )
                        ]
                    ),

                    # Quick Links Column
                    html.Div(
                        children=[
                            html.H4("Quick Links", style={'marginBottom': '1rem'}),
                            html.Ul(
                                style={'listStyle': 'none', 'padding': '0'},
                                children=[
                                    html.Li(
                                        html.A("Home", href="#", style={'color': 'white', 'textDecoration': 'none'})),
                                    html.Li(html.A("Documentation", href="#",
                                                   style={'color': 'white', 'textDecoration': 'none'})),
                                    html.Li(
                                        html.A("API", href="#", style={'color': 'white', 'textDecoration': 'none'})),
                                    html.Li(html.A("Case Studies", href="#",
                                                   style={'color': 'white', 'textDecoration': 'none'}))
                                ]
                            )
                        ]
                    ),

                    # Legal Column
                    html.Div(
                        children=[
                            html.H4("Legal", style={'marginBottom': '1rem'}),
                            html.Ul(
                                style={'listStyle': 'none', 'padding': '0'},
                                children=[
                                    html.Li(html.A("Terms of Service", href="#",
                                                   style={'color': 'white', 'textDecoration': 'none'})),
                                    html.Li(html.A("Privacy Policy", href="#",
                                                   style={'color': 'white', 'textDecoration': 'none'})),
                                    html.Li(html.A("HIPAA Compliance", href="#",
                                                   style={'color': 'white', 'textDecoration': 'none'})),
                                    html.Li(
                                        html.A("Contact", href="#", style={'color': 'white', 'textDecoration': 'none'}))
                                ]
                            )
                        ]
                    ),

                    # Medical Disclaimer
                    html.Div(
                        style={'gridColumn': '1 / -1', 'marginTop': '2rem',
                               'borderTop': '1px solid rgba(255,255,255,0.1)', 'paddingTop': '2rem'},
                        children=[
                            html.P(
                                "This AI diagnostic tool is intended for use by qualified healthcare professionals only alle umbum. The results should not be used as a sole basis for clinical decision-making.",
                                style={'fontSize': '0.85rem', 'opacity': '0.7', 'textAlign': 'center',
                                       'marginBottom': '0.5rem'}
                            ),
                            html.P(
                                "© 2025 RAD.AI Diagnostics. All rights reserved. Version 2.1.0",
                                style={'fontSize': '0.85rem', 'opacity': '0.7', 'textAlign': 'center'}
                            )
                        ]
                    )
                ]
            )
        ]
    )