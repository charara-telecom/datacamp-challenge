# How to participate

Welcome to the Paris Weather Prediction Challenge!

## The Task
Your goal is to predict the `weather_main` category (Clear, Clouds, Rain, etc.) using bi-hourly meteorological data (temperature, humidity, wind, etc.). This is a **Multiclass Classification** task.

## Submission Format
You must submit your code, not your predictions. 
You need to compress a single Python file named exactly **`submission.py`** into a `.zip` archive. 

Inside `submission.py`, you must define a function named `get_model()` which returns an untrained scikit-learn model or Pipeline. The Codabench servers will automatically import your function, train your model on the hidden training data, and evaluate it on the test data.

See the **Seed** page for a working example to get you started!

## Evaluation
Submissions are evaluated based on **Macro F1-Score**.