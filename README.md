# Breast Cancer Predictor (Django)

A minimal Django web app that loads your uploaded scikit-learn model and predicts **Malignant** vs **Benign** from feature inputs that match your CSV.

## Quickstart

```bash
python -m venv .venv
source .venv/bin/activate  # on Windows: .venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Then open http://127.0.0.1:8000

## Notes

- Feature list is generated from the uploaded CSV (numeric columns only) and stored at:
  `predictor/model/feature_order.json`
- The model is loaded from:
  `predictor/model/logistic_regression_model.joblib`
- The app orders inputs to exactly match `feature_order.json` before predicting.
- If your model includes preprocessing (e.g., `Pipeline(StandardScaler(), LogisticRegression())`), predictions should work out-of-the-box.
- This app is a demo and **not medical advice**.

## Project Structure

```
breast_site/
  manage.py
  breast_site/
    settings.py
    urls.py
    wsgi.py
    asgi.py
    predictor/
      views.py
      forms.py
      urls.py
      templates/predictor/
        base.html
        index.html
      static/predictor/css/styles.css
      model/
        logistic_regression_model.joblib
        feature_order.json
  requirements.txt
```
