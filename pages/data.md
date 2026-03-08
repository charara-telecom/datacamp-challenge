# The Dataset

## Data Source
The dataset for this challenge was collected using the **[OpenWeather API]**. It contains historical, bi-hourly meteorological sensor readings for the city of Paris. 

Additional information about the API call and the meaning of each feature can be found in the OpenWeather API documentation: https://openweathermap.org/api/one-call-3?collection=one_call_api_3.0&collection=one_call_api_3.0#history

## Data Preprocessing & Missing Values
Real-world sensor data is rarely perfect, and our raw dataset originally contained several missing values. To prepare the dataset for this challenge, we performed the following initial preprocessing:

* **Rain, Snow, and Wind (`rain_1h`, `snow_1h`, `wind_gust`):** Missing values in these columns were replaced with **`0`**. We made the assumption that a missing value simply meant there was no precipitation or significant wind gusts recorded at that specific time.
* **Visibility (`visibility`):** Missing values for visibility were replaced with the **median** value of the dataset to avoid skewing the data distribution.

*Note: Your models will still need to handle any other missing values or data transformations through your scikit-learn Pipeline (as shown in the Starting Kit).*

## Train & Test Sets
To evaluate your models fairly, the overall dataset has been divided into two separate sets:
* **Train Set:** This is the data you will use to train your machine learning models. It contains all the meteorological features as well as the target variable you are trying to predict.
The observations in the training set range from Tuesday, 26 September 2023 at 14:41:08 to Sunday, 31 August 2025 at 04:41:08, with a 2-hour sampling interval between consecutive observations.
* **Test Set:** This dataset is used to evaluate your model's performance on unseen data. It contains the exact same features as the training set, but the target variable is hidden.
The observations in the test set range from Sunday, 31 August 2025 at 06:41:08 to Monday, 23 February 2026 at 10:41:08, with a 2-hour sampling interval between consecutive observations.

To help you get started quickly, we have provided a **baseline model**. This baseline demonstrates a basic, end-to-end pipeline—from loading the data and applying simple preprocessing to training a standard model and generating predictions. It serves as a solid foundation for you to build upon and beat!

## Available Files
Head over to the **Files** section of the challenge to download everything you need:
* **The Starting Kit:** A downloadable archive containing the baseline model, instructions, and the framework you need to make your first submission.
* **Data Collection Script:** Are you curious about how this dataset was built? We have made our data collection pipeline public! You can find the original Python script used to fetch the raw data from the OpenWeather API and explore how API data extraction works in the real world.