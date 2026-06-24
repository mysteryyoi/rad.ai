from dash import html

def create_modals():
    return html.Div(
        id='image-modal',
        style={
            'display': 'none',
            'position': 'fixed',
            'zIndex': '1000',
            'left': '0',
            'top': '0',
            'width': '100%',
            'height': '100%',
            'backgroundColor': 'rgba(0,0,0,0.9)',
            'overflow': 'auto'
        },
        children=[
            html.Span(
                id='close-modal',
                style={
                    'position': 'absolute',
                    'top': '20px',
                    'right': '35px',
                    'color': '#f1f1f1',
                    'fontSize': '40px',
                    'fontWeight': 'bold',
                    'cursor': 'pointer'
                },
                children="×"
            ),
            html.Div(
                id='modal-image-container',
                style={
                    'display': 'flex',
                    'justifyContent': 'center',
                    'alignItems': 'center',
                    'height': '100%'
                }
            )
        ]
    )