from django.shortcuts import render
from django.conf import settings
from .forms import PredictForm
import joblib, json, numpy as np

# Load model once
model = joblib.load(settings.MODEL_PATH)

# FEATURE_ORDER should just be a list of feature names
with open(settings.FEATURE_ORDER_PATH) as f:
    FEATURE_ORDER = json.load(f)

def index(request):
    prediction = None
    proba_dict = None  # changed from single proba to dict
    label_map = {1: 'Malignant', 0: 'Benign'}
    form = PredictForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        # Ensure ordering matches training
        values = []
        for feat in FEATURE_ORDER:
            if isinstance(feat, str):
                name = feat
            else:
                name = feat.get('name')
            values.append(float(form.cleaned_data[name]))

        X = np.array(values, dtype=float).reshape(1, -1)

        try:
            # Get class probabilities
            probs = model.predict_proba(X)[0]  # [prob_benign, prob_malignant]
            proba_dict = {label_map[i]: f"{p*100:.2f}%" for i, p in enumerate(probs)}
            pred_index = int(np.argmax(probs))
            prediction = label_map.get(pred_index, str(pred_index))
        except Exception:
            # fallback if predict_proba fails
            try:
                pred = model.predict(X)[0]
                prediction = label_map.get(int(pred), str(pred))
                proba_dict = None
            except Exception:
                prediction = "Could not compute prediction (model incompatible with inputs)."
                proba_dict = None

    ctx = {
        'form': form,
        'prediction': prediction,
        'proba_dict': proba_dict,  # updated context
        'feature_count': len(FEATURE_ORDER),
    }
    return render(request, 'predictor/index.html', ctx)
