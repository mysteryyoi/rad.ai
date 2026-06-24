DIAGNOSIS_NOTES = {
    'Cardiomegaly': {
        'description': "Cardiac enlargement with cardiothoracic ratio >0.5, often secondary to hypertension, valvular disease, or cardiomyopathy.",
        'recommendation': "Recommend echocardiography and cardiology consultation."
    },
    'Emphysema': {
        'description': "Destruction of alveolar walls with hyperinflation, flattened diaphragms, and attenuated vascular markings.",
        'recommendation': "Pulmonary function tests and smoking cessation counseling recommended."
    },
    'Effusion': {
        'description': "Abnormal fluid accumulation in pleural space, potentially indicating infection, malignancy, or heart failure.",
        'recommendation': "Consider thoracentesis for diagnostic sampling if clinically indicated."
    },
    'Hernia': {
        'description': "Protrusion of an organ or tissue through a weak spot in the abdominal wall, such as inguinal, femoral, or umbilical regions.",
        'recommendation': "Recommend imaging studies and surgical consultation if symptomatic."
    },
    'Infiltration': {
        'description': "Presence of abnormal substances (e.g., fluids, cells) in lung tissues, indicating possible infection, malignancy, or inflammation.",
        'recommendation': "Obtain chest imaging and consider biopsy for definitive diagnosis."
    },
    'Mass': {
        'description': "Abnormal growth detected in tissues, potentially indicative of benign or malignant pathology.",
        'recommendation': "Advise biopsy and imaging studies to evaluate nature of the lesion."
    },
    'Nodule': {
        'description': "Small, discrete lesion in the lung, often benign but requiring further evaluation if >1cm or irregular.",
        'recommendation': "Suggest follow-up CT imaging and biopsy if malignancy is suspected."
    },
    'Atelectasis': {
        'description': "Partial or complete lung collapse due to airway obstruction or external compression.",
        'recommendation': "Initiate bronchodilator therapy or physiotherapy to restore lung expansion."
    },
    'Pneumothorax': {
        'description': "Air entry into the pleural space causing partial or complete lung collapse.",
        'recommendation': "Perform immediate needle decompression or chest tube insertion based on severity."
    },
    'Pleural_Thickening': {
        'description': "Fibrotic changes in the pleura often linked to chronic inflammation, tuberculosis, or asbestos exposure.",
        'recommendation': "Recommend high-resolution CT and pleural biopsy if malignancy is suspected."
    },
    'Pneumonia': {
        'description': "Infectious inflammation of lung parenchyma often caused by bacteria, viruses, or fungi.",
        'recommendation': "Administer antibiotics, antivirals, or antifungal agents based on suspected pathogen."
    },
    'Fibrosis': {
        'description': "Chronic scarring of lung tissue, reducing its elasticity and impairing respiratory function.",
        'recommendation': "Recommend pulmonary rehabilitation and evaluation for antifibrotic therapy."
    },
    'Edema': {
        'description': "Fluid accumulation in alveoli or interstitial spaces, commonly due to heart failure or lung injury.",
        'recommendation': "Initiate diuretic therapy and evaluate for underlying cardiac or pulmonary causes."
    },
    'Consolidation': {
        'description': "Replacement of air-filled alveoli with fluid, pus, or other material, often seen in infections.",
        'recommendation': "Obtain sputum culture and administer targeted antibiotic therapy."
    }
}

COLOR_SCHEME = {
    'primary': '#4361ee',
    'secondary': '#3f37c9',
    'background': '#f8f9fa',
    'text': '#212529'
}

STYLES = {
    'card': {
        'background': 'white',
        'borderRadius': '12px',
        'boxShadow': '0 8px 32px rgba(0,0,0,0.1)',
        'padding': '2rem',
        'marginBottom': '2rem'
    },
    'button': {
        'primary': {
            'background': '#4361ee',
            'color': 'white',
            'border': 'none',
            'padding': '0.75rem 1.5rem',
            'borderRadius': '12px',
            'fontWeight': '500',
            'cursor': 'pointer'
        }
    }
}