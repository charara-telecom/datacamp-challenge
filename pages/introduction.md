# Introduction

Welcome to the **Paris Weather Prediction Challenge**!

## The Challenge
The objective of this challenge is to build a Machine Learning model capable of predicting the current weather condition in Paris based on raw meteorological sensor data. 

Given a set of bi-hourly measurements (such as temperature, humidity, atmospheric pressure, wind speed, and visibility), your model must classify the weather into one of the main categories (e.g., *Clear, Clouds, Rain, Mist, Snow, Thunderstorm*). 

This is a **Multiclass Classification** problem.

## Why is this interesting?
While predicting common weather conditions like "Clear" or "Clouds" is relatively straightforward, the true challenge lies in the **rare and severe weather events**. 

In our dataset, extreme or specific conditions (like *Thunderstorm* or *Snow*) occur much less frequently than regular cloudy days. This creates a classic **imbalanced dataset** scenario. 

A good predictive model in the real world cannot simply predict the most common class every time. It must be sensitive enough to detect the subtle sensor patterns that precede rare but impactful weather events. 

Accurate detection of rare weather events such as snow, or mist is critical for applications like aviation safety (low visibility or storm alerts), transportation management during hazardous conditions, and early warning systems for severe weather in urban environments.

This is exactly why your models will be evaluated using the **Macro F1-Score**, which ensures that predicting the rare classes accurately is just as important as predicting the common ones!

Good luck, and may the best model win!