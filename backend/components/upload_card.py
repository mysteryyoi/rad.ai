from dash import dcc, html
from .constants import STYLES

def create_upload_card():
    return html.Div(
        style=STYLES['card'],
        children=[
            html.H3(
                "Upload Imaging",
                style={
                    'color': '#212529',
                    'marginBottom': '1.5rem',
                    'position': 'relative'
                }
            ),
            dcc.Upload(
                id='upload-data',
                children=html.Div([
                    html.I(className="fas fa-cloud-upload-alt fa-3x"),
                    html.P(
                        "Drag & drop DICOM or JPEG images",
                        style={
                            'fontSize': '1.1rem',
                            'margin': '1rem 0 0.5rem',
                            'fontWeight': '500'
                        }
                    ),
                    html.P(
                        "or click to browse files",
                        style={
                            'fontSize': '0.9rem',
                            'color': '#9ca3af'
                        }
                    )
                ]),
                style={
                    'width': '100%',
                    'height': '250px',
                    'border': '2px dashed #d1d5db',
                    'borderRadius': '12px',
                    'display': 'flex',
                    'flexDirection': 'column',  # Added
                    'alignItems': 'center',
                    'justifyContent': 'center',
                    'marginBottom': '1.5rem',
                    'cursor': 'pointer',
                    'background': '#f9fafb'
                },
                multiple=False  # Important restriction
            ),
            html.Div(id='upload-preview'),  # Separate preview container
            html.Div(
                style={
                    'display': 'flex',
                    'alignItems': 'center',
                    'gap': '1rem'
                },
                children=[
                    html.Button(
                        "Analyze Image",
                        id='diagnose-button',
                        n_clicks=0,  # Critical initialization
                        style={
                            **STYLES['button']['primary'],
                            'flex': '1'
                        },
                        disabled=True
                    ),
                    html.Div(
                        id='loading-spinner',
                        style={
                            'width': '40px',
                            'height': '40px',
                            'display': 'none',
                            'alignItems': 'center',
                            'justifyContent': 'center'
                        },
                        children=[
                            html.Div(
                                style={
                                    'width': '24px',
                                    'height': '24px',
                                    'border': '3px solid rgba(67, 97, 238, 0.2)',
                                    'borderTop': '3px solid #4361ee',
                                    'borderRadius': '50%',
                                    'animation': 'spin 1s linear infinite'
                                }
                            )
                        ]
                    )
                ]
            )
        ]
    )