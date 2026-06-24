import dash
from dash import html, dcc
import os
from components.header import create_header
from components.upload_card import create_upload_card
from components.results_card import create_results_card
from components.patient_form import create_patient_form
from components.footer import create_footer
from components.modals import create_modals

# Initialize the app
app = dash.Dash(__name__,
               suppress_callback_exceptions=True,
               external_stylesheets=[
                   "https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css",
                   "https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600&display=swap",
                   "/assets/css/styles.css"  # Added custom CSS
               ])

# Create directories if they don't exist
os.makedirs('uploads', exist_ok=True)
os.makedirs('reports', exist_ok=True)

app.layout = html.Div(
    id='app-container',
    children=[
        create_header(),
        html.Main(
            className='main-content',
            style={
                'display': 'grid',
                'gridTemplateColumns': '1fr 1.5fr',  # Wider results column
                'gap': '2rem',
                'maxWidth': '1400px',
                'margin': '0 auto',
                'padding': '2rem'
            },
            children=[
                html.Div(
                    className='left-panel',
                    children=[
                        create_patient_form(),
                        create_upload_card()
                    ]
                ),
                create_results_card()
            ]
        ),
        create_footer(),
        create_modals(),
        # Hidden storage
        html.Div(id='heatmap-store', style={'display': 'none'}),
        html.Div(id='original-image-store', style={'display': 'none'}),
        html.Div(id='patient-data-store', style={'display': 'none'}),
        html.Div(id='report-store', style={'display': 'none'}),
        # Interval components
        dcc.Interval(id='server-ping-interval', interval=60*1000),  # 1 minute
        dcc.Store(id='session-store', storage_type='session')
    ]
)

# Import and register callbacks
from callbacks import register_callbacks
register_callbacks(app)

if __name__ == '__main__':
    app.run(debug=False, port=8050)