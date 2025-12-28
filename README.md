# Breast Cancer Expert System

A rule-based expert system for breast cancer risk assessment and prediction. This project provides a Flask-based API that evaluates various factors and symptoms to provide a risk assessment.

## Project Overview

The Breast Cancer Expert System uses a knowledge base of rules to determine the likelihood or risk level of breast cancer based on inputs such as physical symptoms (e.g., lumps, nipple discharge), family history, and other risk factors (e.g., age, BRCA gene mutation).

## Tech Stack

- **Language**: Python 3.x
- **Web Framework**: Flask
- **Logic**: Rule-based expert system

## Project Structure

- `api.py`: The Flask application that serves as the API entry point.
- `model.py`: Implements the `BreastCancerExpertSystem` logic, including the evaluation of conditions against the knowledge base.
- `ruls.py`: Contains the knowledge base (rules) which define the "If-Then" logic for various risk levels.
- `example.txt`: Contains example JSON request and response payloads for testing the API.

## Getting Started

### Prerequisites

- Python 3.x
- Flask

### Installation

1. Install Flask using pip:
   ```bash
   pip install flask
   ```

### Running the Project

1. Start the Flask server:
   ```bash
   python api.py
   ```
2. The server will start on `http://127.0.0.1:5000`.

## API Usage

### Predict Risk

- **Endpoint**: `/get_prediction`
- **Method**: `POST`
- **Content-Type**: `application/json`

#### Example Request

```json
{
    "answers": {
        "lump_in_breast": "yes",
        "family_history_breast_cancer": "no",
        "age_over_50": "yes"
    }
}
```

#### Example Response

```json
{
    "prediction": "Prediction: Possible breast cancer"
}
```

## Knowledge Base

The system evaluates rules defined in `ruls.py`. Each rule consists of:
- **If**: A list of conditions (fact name and true/false value).
- **Then**: The resulting prediction if all conditions are met.

Risk levels include:
- Possible breast cancer
- High risk breast cancer
- Moderate risk breast cancer
- Very high risk breast cancer
- Unlikely breast cancer
- Lower risk breast cancer
