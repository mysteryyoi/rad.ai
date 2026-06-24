from dash import dcc, html
from .constants import STYLES


def create_patient_form():
    return html.Div(
        style=STYLES['card'],
        children=[
            html.H3("Patient Information", style={'marginBottom': '20px'}),
            html.Div([
                html.Label("Patient Name", style={'display': 'block', 'marginBottom': '5px'}),
                dcc.Input(id='patient-name', type='text', style={'width': '100%', 'padding': '8px'})
            ], style={'marginBottom': '15px'}),

            html.Div([
                html.Label("Age", style={'display': 'block', 'marginBottom': '5px'}),
                dcc.Input(id='patient-age', type='number', style={'width': '100%', 'padding': '8px'})
            ], style={'marginBottom': '15px'}),

            html.Div([
                html.Label("Sex", style={'display': 'block', 'marginBottom': '5px'}),
                dcc.Dropdown(
                    id='patient-sex',
                    options=[
                        {'label': 'Male', 'value': 'M'},
                        {'label': 'Female', 'value': 'F'},
                        {'label': 'Other', 'value': 'O'}
                    ],
                    style={'width': '100%'}
                )
            ], style={'marginBottom': '15px'}),

            html.Div([
                html.Label("Symptoms/Cause", style={'display': 'block', 'marginBottom': '5px'}),
                dcc.Textarea(
                    id='patient-symptoms',
                    style={'width': '100%', 'height': '80px', 'padding': '8px'}
                )
            ])
        ]
    )