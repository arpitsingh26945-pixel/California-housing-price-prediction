# California-housing-price-prediction

A Machine Learning project that predicts median house values in California using **Linear Regression**. This project covers the complete workflow, including data analysis, feature engineering, model training, evaluation, and model serialization.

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

## Feature Engineering

During experimentation, the following changes were made:

- Removed `AveOccup` because excluding it improved cross-validation performance.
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
├── .gitignore
├── LICENSE
├── README.md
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

### 3. Open the Jupyter Notebook

```bash
jupyter notebook
```

Open `notebooks/regression_project.ipynb` to explore the complete workflow.

## Model Serialization

The trained Linear Regression model is saved using Python's Pickle module.

```python
import pickle

with open("models/regmodel.pkl", "rb") as file:
    model = pickle.load(file)
```

**Note:** The saved model expects the six engineered input features in the same format and order used during training. `BedroomRatio` must be calculated before prediction.

Only load pickle files from trusted sources.


## Author

**Arpit Singh**

GitHub: [arpitsingh26945-pixel](https://github.com/arpitsingh26945-pixel)