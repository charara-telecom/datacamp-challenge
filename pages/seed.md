# Seed (Starting Kit)

To help you get started, here is a complete and valid `submission.py` file. It uses a scikit-learn `Pipeline` to handle missing values and train a baseline Logistic Regression model.

You can copy-paste this code into a `submission.py` file, zip it, and submit it right away to get your first score on the leaderboard!

    from sklearn.compose import ColumnTransformer
    from sklearn.impute import SimpleImputer
    from sklearn.pipeline import Pipeline
    from sklearn.linear_model import LogisticRegression

    def get_model():
        features = [
            "temp", "feels_like", "pressure", "humidity", "dew_point",
            "clouds", "visibility", "wind_speed", "wind_gust", "wind_deg",
            "rain_1h", "snow_1h"
        ]

        num_pipeline = Pipeline(steps=[
            ('imputer', SimpleImputer(strategy='constant', fill_value=0)),
            ('scaler', StandardScaler())
        ])

        preprocessor = ColumnTransformer(
            transformers=[
                ('num', num_pipeline, features)
            ],
            remainder='drop' 
        )

        model = Pipeline(steps=[
            ('preprocessor', preprocessor),
            ('classifier', LogisticRegression(
                max_iter=1000, 
                class_weight="balanced", 
                random_state=42
            ))
        ])

        return model