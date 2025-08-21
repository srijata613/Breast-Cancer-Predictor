import json
from django import forms
import os

# Load feature names
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
with open(os.path.join(BASE_DIR, "predictor", "model", "feature_order.json")) as f:
    FEATURES = json.load(f)

class PredictForm(forms.Form):
    def __init__(self, *args, **kwargs):
        super(PredictForm, self).__init__(*args, **kwargs)
        for feat in FEATURES:
            self.fields[feat] = forms.FloatField(
                label=feat,
                required=True,
                widget=forms.NumberInput(attrs={'class': 'form-control'})
            )
