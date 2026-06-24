from dash import html, dcc
from .constants import STYLES, DIAGNOSIS_NOTES
def create_results_card():
    return html.Div(
        className="diagnostic-results",
        style={
            **STYLES['card'],
            'minHeight': '400px',
            'maxHeight': '90vh',  # Prevent vertical overflow
            'display': 'flex',
            'flexDirection': 'column',
            'gap': '1.5rem',
            'overflowY': 'auto'  # Add scroll if content exceeds height
        },
        children=[
            # Header with title and badge - fixed height
            html.Div(
                style={
                    'display': 'flex',
                    'justifyContent': 'space-between',
                    'alignItems': 'center',
                    'flexShrink': 0,  # Prevent expansion
                    'height': '60px'  # Fixed height
                },
                children=[
                    html.H3("Diagnostic Results",
                           style={'margin': 0, 'fontSize': '1.25rem'}),
                    html.Div("AI Analysis",
                            style={
                                'background': '#4361ee',
                                'color': 'white',
                                'padding': '0.25rem 0.5rem',
                                'borderRadius': '4px',
                                'fontSize': '0.75rem'
                            })
                ]
            ),

            # Image comparison container - fixed aspect ratio
            html.Div(
                id='image-comparison-container',
                style={
                    'display': 'flex',
                    'gap': '1rem',
                    'height': '300px',
                    'flexShrink': 0  # Prevent vertical expansion
                },
                children=[
                    html.Div(
                        className="image-panel",
                        style={
                            'flex': '1',
                            'borderRadius': '12px',
                            'overflow': 'hidden',
                            'background': '#f3f4f6',
                            'minWidth': 0  # Prevent horizontal expansion
                        },
                        children=[
                            html.H5("Original Image",
                                   style={
                                       'textAlign': 'center',
                                       'margin': '0.5rem 0'
                                   }),
                            html.Div(
                                id='original-image-display',
                                style={
                                    'height': 'calc(100% - 2rem)',
                                    'display': 'flex',
                                    'justifyContent': 'center',
                                    'alignItems': 'center',
                                    'overflow': 'hidden'
                                }
                            )
                        ]
                    ),
                    html.Div(
                        className="image-panel",
                        style={
                            'flex': '1',
                            'borderRadius': '12px',
                            'overflow': 'hidden',
                            'background': '#f3f4f6',
                            'minWidth': 0  # Prevent horizontal expansion
                        },
                        children=[
                            html.H5("AI Analysis",
                                   style={
                                       'textAlign': 'center',
                                       'margin': '0.5rem 0'
                                   }),
                            html.Div(
                                id='heatmap-display',
                                style={
                                    'height': 'calc(100% - 2rem)',
                                    'display': 'flex',
                                    'justifyContent': 'center',
                                    'alignItems': 'center',
                                    'overflow': 'hidden'
                                }
                            )
                        ]
                    )
                ]
            ),

            # Diagnosis output - scrollable if needed
            html.Div(
                id='diagnosis-output',
                style={
                    'background': '#f8f9fa',
                    'borderRadius': '12px',
                    'padding': '1.5rem',
                    'flexGrow': 1,  # Takes remaining space
                    'minHeight': '150px',
                    'overflowY': 'auto'
                }
            ),

            # Clinical notes - fixed maximum height
            html.Div(
                id='diagnosis-note',
                style={
                    'background': '#edf2ff',
                    'borderLeft': '4px solid #4361ee',
                    'borderRadius': '12px',
                    'padding': '1.5rem',
                    'maxHeight': '200px',
                    'overflowY': 'auto',
                    'flexShrink': 0
                }
            ),

            # Version footer - fixed height
            html.Div(
                style={
                    'display': 'flex',
                    'justifyContent': 'space-between',
                    'alignItems': 'center',
                    'fontSize': '0.75rem',
                    'color': '#6c757d',
                    'flexShrink': 0,
                    'height': '30px'
                },
                children=[
                    html.Div("v3.0.0"),
                    html.Div("Server ⏰"),
                    dcc.Interval(id='server-ping', interval=5000)
                ]
            )
        ]
    )