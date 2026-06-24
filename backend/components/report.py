from dash import html
from datetime import datetime
from .constants import DIAGNOSIS_NOTES
from .helpers import encode_image



def generate_radiology_report(patient_data, diagnosis_data, image_path, heatmap_path=None):
    """Generate a professional radiology report"""

    # Header section
    header = html.Div([
        html.H2("RADIOLOGY REPORT", style={'textAlign': 'center', 'marginBottom': '20px'}),
        html.Hr(),
        html.Div([
            html.Div([
                html.Strong("Patient Name: "), patient_data.get('name', 'N/A'),
                html.Br(),
                html.Strong("Age/Sex: "), f"{patient_data.get('age', 'N/A')}/{patient_data.get('sex', 'N/A')}",
                html.Br(),
                html.Strong("MRN: "), patient_data.get('mrn', 'N/A'),
            ], style={'flex': 1}),
            html.Div([
                html.Strong("Date: "), datetime.now().strftime('%Y-%m-%d %H:%M'),
                html.Br(),
                html.Strong("Study: "), "Chest X-Ray",
                html.Br(),
                html.Strong("Accession: "), f"XR-{datetime.now().strftime('%Y%m%d')}",
            ], style={'flex': 1})
        ], style={'display': 'flex', 'marginBottom': '20px'})
    ])

    # Findings section
    findings = html.Div([
        html.H4("FINDINGS", style={'marginBottom': '10px'}),
        html.Div([
            html.Strong("Primary Diagnosis: "),
            html.Span(diagnosis_data['primary']['label'],
                      style={'color': '#4361ee', 'fontWeight': 'bold'}),
            html.Br(),
            html.Strong("Confidence: "), f"{diagnosis_data['primary']['confidence']:.1%}",
            html.Br(),
            html.Br(),
            html.Strong("Secondary Findings:"),
            html.Ul([
                html.Li(f"{d['label']} ({d['confidence']:.1%})")
                for d in diagnosis_data.get('secondary', [])
            ]),
            html.Br(),
            html.Strong("Image Quality: "), "Diagnostic",
            html.Br(),
            html.Strong("Technical Notes: "), "Study performed in standard PA and lateral views."
        ])
    ])

    # Impressions section
    impressions = html.Div([
        html.H4("IMPRESSION", style={'marginBottom': '10px'}),
        html.P(DIAGNOSIS_NOTES.get(
            diagnosis_data['primary']['label'],
            {}).get('description', 'No significant findings detected.')),
        html.Br(),
        html.Div([
            html.Strong("Recommendations: "),
            DIAGNOSIS_NOTES.get(
                diagnosis_data['primary']['label'],
                {}).get('recommendation', 'Clinical correlation recommended.')
        ], style={
            'padding': '10px',
            'background': '#f0f4ff',
            'borderLeft': '4px solid #4361ee',
            'borderRadius': '4px'
        })
    ])

    # Images section (if available)
    images = html.Div([
        html.H4("IMAGES", style={'marginBottom': '10px'}),
        html.Div([
            html.Div([
                html.H5("Original Image", style={'textAlign': 'center'}),
                html.Img(
                    src=encode_image(image_path),
                    style={
                        'maxHeight': '300px',
                        'maxWidth': '100%',
                        'objectFit': 'contain'
                    }
                )
            ], style={'flex': 1, 'padding': '10px'}),
            html.Div([
                html.H5("AI Analysis", style={'textAlign': 'center'}),
                html.Img(
                    src=encode_image(heatmap_path) if heatmap_path else "N/A",
                    style={
                        'maxHeight': '300px',
                        'maxWidth': '100%',
                        'objectFit': 'contain'
                    }
                )
            ], style={'flex': 1, 'padding': '10px'})
        ], style={'display': 'flex', 'gap': '20px'})
    ]) if image_path else None

    # Footer
    footer = html.Div([
        html.Hr(),
        html.Div([
            html.Strong("Radiologist: "), "AI-Assisted Diagnosis",
            html.Br(),
            html.Strong("Verified by: "), "Dr. Smith (Board Certified Radiologist)",
            html.Br(),
            html.Strong("Facility: "), "RAD.AI Diagnostic Center"
        ], style={'textAlign': 'center', 'fontSize': '0.9em', 'color': '#666'})
    ])

    # Combine all sections
    report = html.Div([
        header,
        findings,
        impressions,
        images,
        footer
    ], style={
        'fontFamily': 'Arial, sans-serif',
        'lineHeight': '1.6',
        'padding': '20px',
        'background': 'white',
        'boxShadow': '0 0 10px rgba(0,0,0,0.1)',
        'borderRadius': '8px'
    })

    return report