import pickle
from flask import Flask, request, jsonify, render_template
import numpy as np
import pandas as pd

from pathlib import Path


app = Flask(__name__)


# Load the model
model_path = Path(__file__).resolve().parent / "models" / "regmodel.pkl"
regmodel = pickle.load(open(model_path, 'rb'))


# Home route
@app.route('/')
def home():
    return render_template('home.html')


# Prediction API
@app.route('/predict_api', methods=['POST'])
def predict_api():

    try:
        data = request.json['data']

        AveRooms = float(data['AveRooms'])
        AveBedrms = float(data['AveBedrms'])

        if AveRooms == 0:
            return jsonify({"error": "AveRooms cannot be zero"}), 400

        BedroomRatio = AveBedrms / AveRooms

        features = [
            float(data['MedInc']),
            float(data['HouseAge']),
            float(data['Population']),
            float(data['Latitude']),
            float(data['Longitude']),
            BedroomRatio
        ]

        new_data = pd.DataFrame([features], columns=[
            'MedInc', 'HouseAge', 'Population',
            'Latitude', 'Longitude', 'BedroomRatio'
        ])

        output = regmodel.predict(new_data)

        if output[0] <= 0:
            return jsonify({
                "error": "Unable to provide a reliable prediction for these inputs."
            }), 422

        return jsonify(float(output[0]))

    except (KeyError, TypeError, ValueError):
        return jsonify({
            "error": "Please provide valid input data."
        }), 400


# HTML form prediction
@app.route('/predict', methods=['POST'])
def predict():

    try:
        data = [float(x) for x in request.form.values()]

        if len(data) != 7:
            return render_template(
                "home.html",
                prediction_text="Please provide all 7 input features."
            )

        MedInc, HouseAge, AveRooms, AveBedrms, Population, Latitude, Longitude = data

        if AveRooms == 0:
            return render_template(
                "home.html",
                prediction_text="AveRooms cannot be zero."
            )

        BedroomRatio = AveBedrms / AveRooms

        final_input = pd.DataFrame([[
            MedInc, HouseAge, Population,
            Latitude, Longitude, BedroomRatio
        ]], columns=[
            'MedInc', 'HouseAge', 'Population',
            'Latitude', 'Longitude', 'BedroomRatio'
        ])

        output = regmodel.predict(final_input)[0]
        if output <= 0:
            return render_template(
                "home.html",
                prediction_text="Unable to provide a reliable prediction. Please check your input values.",
                values=request.form
            )

        return render_template(
            "home.html",
            prediction_text="Predicted House Price: ${:,.2f}".format(output * 100000),
            values=request.form
        )

    except (TypeError, ValueError):
        return render_template(
            "home.html",
            prediction_text="Please enter valid numeric values."
        )


if __name__ == "__main__":
    app.run(debug=True)