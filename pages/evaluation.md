# Evaluation

## Evaluation Metrics

The performance of models in this challenge will be evaluated using the **macro-averaged F1-score**. The F1-score combines **precision** and **recall** into a single metric that measures how well a model balances correctly identifying instances of a class while avoiding false predictions.



For a given class, the F1-score is defined as:

$$F1 = \frac{2 \times Precision \times Recall}{Precision + Recall}$$

where precision and recall are defined as:

$$Precision = \frac{TP}{TP + FP}$$

$$Recall = \frac{TP}{TP + FN}$$

In a multi-class classification setting, the **macro F1-score** is computed by calculating the F1-score independently for each class and then averaging them:

$$F1_{macro} = \frac{1}{K}\sum_{k=1}^{K} F1_k$$

where $K$ is the number of classes and $F1_k$ is the F1-score for class $k$. This averaging method assigns **equal importance to each class**, regardless of how frequently it appears in the dataset. This is particularly important for this challenge because the distribution of `weather_main` is **imbalanced**, with common conditions such as *Clear* and *Clouds* appearing much more frequently than rare events like *Snow* or *Thunderstorm*. Using the macro F1-score therefore ensures that models are evaluated based on their ability to perform well across **all weather categories**, not only the most frequent ones.