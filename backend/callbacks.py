from dash import Input, Output, State, html, dcc
from dash.exceptions import PreventUpdate
import json
from datetime import datetime
import os
import base64
from components.helpers import encode_image, save_report
from components.constants import DIAGNOSIS_NOTES
from prediction_2 import predict_chest_xray


def register_callbacks(app):
    # Store upload and show preview
    @app.callback(
        [Output('upload-preview', 'children'),
         Output('original-image-store', 'children')],
        Input('upload-data', 'contents'),
        State('upload-data', 'filename'),
        prevent_initial_call=True
    )
    def update_upload_preview(contents, filename):
        if not contents:
            return None, None

        content_type, content_string = contents.split(',')
        file_ext = filename.split('.')[-1].lower()

        # Validate image type
        if file_ext not in ['jpg', 'jpeg', 'png', 'dcm']:
            return html.Div("Invalid file type", style={'color': 'red'}), None

        # Save file
        os.makedirs('uploads', exist_ok=True)
        filepath = os.path.join('uploads', f"upload_{datetime.now().strftime('%Y%m%d_%H%M%S')}.{file_ext}")

        with open(filepath, 'wb') as f:
            f.write(base64.b64decode(content_string))

        # Create preview
        preview = html.Img(
            src=contents,
            style={
                'maxWidth': '100%',
                'maxHeight': '200px',
                'marginTop': '10px',
                'borderRadius': '8px'
            }
        )

        return preview, filepath

    # Enable/disable analyze button
    @app.callback(
        Output('diagnose-button', 'disabled'),
        [Input('upload-data', 'contents'),
         Input('patient-name', 'value')]
    )
    def toggle_analyze_button(contents, patient_name):
        # Button enabled only when both exist
        return not (contents and patient_name)

    # Loading spinner
    @app.callback(
        Output('loading-spinner', 'style'),
        Input('diagnose-button', 'n_clicks'),
        State('upload-data', 'contents'),
        prevent_initial_call=True
    )
    def show_loading(n_clicks, contents):
        if n_clicks and contents:
            return {'display': 'flex'}
        return {'display': 'none'}
    def show_spinner(n_clicks, contents):
        if n_clicks and contents:
            return {'display': 'flex', 'alignItems': 'center', 'justifyContent': 'center'}
        return {'display': 'none'}

    # Main analysis callback
    # Main analysis callback - FIXED VERSION
    @app.callback(
        [Output('heatmap-store', 'children'),
         Output('original-image-display', 'children'),
         Output('heatmap-display', 'children'),
         Output('diagnosis-output', 'children'),
         Output('diagnosis-note', 'children'),
         Output('report-store', 'children')],
        Input('diagnose-button', 'n_clicks'),
        [State('original-image-store', 'children'),
         State('patient-data-store', 'children')],
        prevent_initial_call=True
    )
    def analyze_image(n_clicks, image_path, patient_data_json):
        if not n_clicks:
            raise PreventUpdate

        if not image_path or not os.path.exists(image_path):
            error_msg = html.Div("Invalid image path", style={'color': 'red'})
            return None, error_msg, None, error_msg, None, None

        try:
            # Load patient data
            patient_data = json.loads(patient_data_json) if patient_data_json else {}

            # Call model prediction - ADD DEBUGGING HERE
            print(f"[DEBUG] Calling predict_chest_xray with: {image_path}")  # Debug line
            result = predict_chest_xray(image_path)
            print(f"[DEBUG] Prediction result: {result}")  # Debug line

            if not result:
                raise ValueError("Prediction returned empty result")
            if 'error' in result:
                raise ValueError(result['error'])

            heatmap_path = result.get("heatmap_path")
            predictions = result.get("predictions", [])

            # DEBUG predictions
            print(f"[DEBUG] Predictions received: {predictions}")  # Debug line

            # Create image displays
            original_img = html.Img(
                src=encode_image(image_path),
                style={
                    'width': '100%',
                    'height': '100%',
                    'objectFit': 'contain',
                    'borderRadius': '8px'
                }
            )

            heatmap_img = html.Img(
                src=encode_image(heatmap_path) if heatmap_path else None,
                style=original_img.style
            )

            # Generate diagnosis output
            if not predictions:
                print("[DEBUG] No predictions found in result")  # Debug line
                diagnosis_output = html.Div(
                    "No significant findings detected",
                    style={'color': '#666'}
                )
                diagnosis_note = html.Div()
            else:
                # Ensure predictions is a list of dictionaries with 'label' and 'confidence'
                if not all(isinstance(p, dict) and 'label' in p and 'confidence' in p for p in predictions):
                    raise ValueError(
                        "Invalid predictions format - expected list of dicts with 'label' and 'confidence'")

                top_diagnosis = max(predictions, key=lambda x: x['confidence'])

                diagnosis_output = html.Div([
                    html.H4(
                        f"Primary Diagnosis: {top_diagnosis['label']}",
                        style={'marginBottom': '0.5rem'}
                    ),
                    html.P(
                        f"Confidence: {top_diagnosis['confidence']:.1%}",
                        style={'fontSize': '1.1rem'}
                    ),
                    dcc.Graph(
                        figure={
                            'data': [{
                                'x': [d['label'] for d in predictions],
                                'y': [d['confidence'] for d in predictions],
                                'type': 'bar',
                                'marker': {'color': '#4361ee'}
                            }],
                            'layout': {
                                'title': 'Diagnosis Probabilities',
                                'yaxis': {'range': [0, 1]}
                            }
                        },
                        config={'displayModeBar': False},
                        style={'height': '250px'}
                    )
                ])

                # Get clinical notes
                note = DIAGNOSIS_NOTES.get(top_diagnosis['label'], {
                    'description': "No additional information available.",
                    'recommendation': ""
                })

                diagnosis_note = html.Div([
                    html.H5("Clinical Notes", style={'marginBottom': '0.5rem'}),
                    html.P(note['description']),
                    html.Div(
                        [
                            html.Strong("Recommendation: "),
                            note['recommendation']
                        ],
                        style={
                            'marginTop': '1rem',
                            'padding': '0.75rem',
                            'background': 'rgba(67, 97, 238, 0.1)',
                            'borderRadius': '8px'
                        }
                    ) if note['recommendation'] else None
                ])

            # Generate report
            report_data = {
                'patient': patient_data,
                'image_path': image_path,
                'heatmap_path': heatmap_path,
                'diagnosis': predictions,
                'timestamp': datetime.now().isoformat(),
                'model_version': '1.0.0'
            }

            report_path = save_report(report_data)

            return (
                heatmap_path,
                original_img,
                heatmap_img,
                diagnosis_output,
                diagnosis_note,
                report_path
            )

        except Exception as e:
            error_msg = html.Div([
                html.H4("Analysis Error", style={'color': 'red', 'marginBottom': '0.5rem'}),
                html.P(str(e)),
                html.P("Please check the console for more details.")
            ])
            print(f"[ERROR] Analysis failed: {str(e)}")  # Log full error
            import traceback
            traceback.print_exc()  # Print full traceback
            return None, error_msg, None, error_msg, None, None