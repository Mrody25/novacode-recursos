# -*- coding: utf-8 -*-
"""Demo gratuita de regresión lineal con datos sintéticos de alquiler.

Uso:
    pip install scikit-learn
    python demo_regresion.py

Genera un dataset ficticio (superficie y habitaciones -> precio mensual),
separa train/test, entrena una regresión lineal y muestra MAE, RMSE y R².
Los datos son 100 % sintéticos: no representan alquileres reales.
"""
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split


def main() -> None:
    rng = np.random.default_rng(42)
    n = 300
    superficie = rng.uniform(30, 150, n).round(1)
    habitaciones = np.clip(np.round(superficie / 35 + rng.normal(0, 0.5, n)), 1, 5)
    ruido = rng.normal(0, 80, n)
    precio = 10 * superficie + 150 * habitaciones + 400 + ruido

    X = np.column_stack([superficie, habitaciones])
    X_train, X_test, y_train, y_test = train_test_split(X, precio, test_size=0.2, random_state=42)

    model = LinearRegression()
    model.fit(X_train, y_train)
    pred = model.predict(X_test)

    print("Demo NovaCode · regresión lineal con datos sintéticos de alquiler")
    print(f"MAE : {mean_absolute_error(y_test, pred):.2f}")
    print(f"RMSE: {mean_squared_error(y_test, pred) ** 0.5:.2f}")
    print(f"R²  : {r2_score(y_test, pred):.3f}")
    ejemplo = model.predict([[70, 2]])[0]
    print(f"Predicción para 70 m² y 2 habitaciones: {ejemplo:.2f}")


if __name__ == "__main__":
    main()
