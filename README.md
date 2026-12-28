# California-housing-price-prediction

A Machine Learning project that predicts median house values in California using **Linear Regression**. This project covers the complete workflow, including data analysis, feature engineering, model training, evaluation, model serialization, and deployment through a Flask web application.

## Project Overview

The goal of this project is to build a Linear Regression model that estimates California house prices based on housing and demographic features.

The project uses the California Housing dataset provided by Scikit-learn.

## Tech Stack

- Python
- NumPy
- Pandas
- Matplotlib
- Seaborn
- Scikit-learn
- Jupyter Notebook
- Pickle
- Flask
- HTML
- CSS

## Dataset

The project uses the California Housing dataset.

- Total observations: 20,640
- Original features: 8
- Target variable: `MedHouseVal`
- Target unit: $100,000

The target represents the median house value for California census block groups.

## Project Workflow

1. Data Loading and Understanding
2. Exploratory Data Analysis (EDA)
3. Data Visualization
4. Train-Test Split
5. Feature Selection
6. Feature Engineering
7. Feature Scaling using StandardScaler
8. Linear Regression Model Training
9. Model Evaluation
10. Model Serialization using Pickle
11. Model Deployment using Flask
12. Web Interface Development

## Feature Engineering

During experimentation, the following changes were made:

- Removed `AveOccup` because excluding it improved model performance.
- Created a new feature `BedroomRatio`:

  `BedroomRatio = AveBedrms / AveRooms`

- Removed the original `AveRooms` and `AveBedrms` features after creating the ratio.
- Tested a latitude-longitude interaction feature but did not retain it because it did not improve performance.

### Final Features

- `MedInc`
- `HouseAge`
- `Population`
- `Latitude`
- `Longitude`
- `BedroomRatio`

## Model Performance

The final model was evaluated using a held-out test dataset.

| Metric | Result |
|---|---:|
| R² Score | 0.6221 |
| MAE | 0.5252 |
| RMSE | 0.7093 |

The model explains approximately 62.21% of the variance in the test dataset.

**Note:** These metrics are measured in the original target units, where one unit represents $100,000.

## Project Structure

```text
California-housing-price-prediction/
│
├── data/
│   ├── raw/
│   │   └── california_housing.csv
│   │
│   └── processed/
│       ├── train.csv
│       └── test.csv
│
├── notebooks/
│   └── regression_project.ipynb
│
├── models/
│   └── regmodel.pkl
│
├── templates/
│   └── home.html
│
├── app.py
├── requirements.txt
├── .gitignore
├── LICENSE
└── README.md
```

## Installation and Usage

### 1. Clone the repository

```bash
git clone https://github.com/arpitsingh26945-pixel/California-housing-price-prediction.git
```

### 2. Navigate to the project directory

```bash
cd California-housing-price-prediction
```

### 3. Create and activate the Conda environment

```bash
conda create -p venv python=3.11 -y
conda activate ./venv
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Open the Jupyter Notebook

```bash
jupyter notebook
```

Open `notebooks/regression_project.ipynb` to explore the complete Machine Learning workflow.

## Model Serialization

The trained Linear Regression model is saved using Python's Pickle module.

```python
import pickle

with open("models/regmodel.pkl", "rb") as file:
    model = pickle.load(file)
```

**Note:** The saved model expects the six engineered input features in the same format and order used during training. `BedroomRatio` must be calculated before prediction.

Only load pickle files from trusted sources.

## Web Application

The trained model is integrated into a Flask web application that allows users to predict California house prices through a simple web interface.

### Features

- User-friendly form for entering housing details.
- Displays input units to guide users.
- Validates latitude and longitude against the observed dataset ranges.
- Preserves previously entered values after form submission.
- Calculates the required `BedroomRatio` automatically.
- Displays predicted house prices in US dollars.
- Handles invalid inputs and non-positive predictions.
- Provides a JSON-based prediction API.

### Running the Web Application

After installing the dependencies and activating the Conda environment, run:

```bash
python app.py
```

Open the following URL in your browser:

```text
http://127.0.0.1:5000/
```

Enter the housing details in the form and click the **Predict House Price** button to get the estimated price.

### API Endpoint

The application also provides a JSON-based prediction endpoint.

**Endpoint:** `/predict_api`

**Method:** `POST`

Example request body:

```json
{
    "data": {
        "MedInc": 4.5,
        "HouseAge": 20,
        "AveRooms": 5.5,
        "AveBedrms": 1.2,
        "Population": 1000,
        "Latitude": 34.05,
        "Longitude": -118.25
    }
}
```

The API calculates `BedroomRatio` internally and uses the trained model to generate a prediction.

## Limitations

- The model is trained on historical California housing data derived from the 1990 US Census.
- Predictions may not reflect current real estate market prices.
- Linear Regression may produce unreliable estimates for unusual or out-of-distribution inputs.
- The dataset's target values have an upper cap, which limits the model's ability to represent higher house values.
- This project is intended for educational and demonstration purposes, not actual property valuation.

## Author

**Arpit Singh**

GitHub: [arpitsingh26945-pixel](https://github.com/arpitsingh26945-pixel)