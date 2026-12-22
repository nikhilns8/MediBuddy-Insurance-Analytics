# MediBuddy insurance charge prediction - reproducible model script
import pandas as pd
from sklearn.model_selection import train_test_split, GridSearchCV, KFold
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# Update paths if running outside the delivered project folder
personal = pd.read_excel("Medibuddy insurance data personal details (1) (2).xlsx")
price = pd.read_excel("Medibuddy Insurance Data Price (1) (2).xlsx")
df = price.merge(personal, on="Policy no.", how="inner", validate="one_to_one")
X = df[["age", "sex", "bmi", "children", "smoker", "region"]]
y = df["charges in INR"]
cat = ["sex", "smoker", "region"]; num = ["age", "bmi", "children"]
prep = ColumnTransformer([("cat", OneHotEncoder(handle_unknown="ignore"), cat), ("num", StandardScaler(), num)])
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
pipe = Pipeline([("prep", prep), ("model", RandomForestRegressor(random_state=42, n_jobs=1))])
params = {"model__n_estimators": [150, 250], "model__max_depth": [None, 10], "model__min_samples_leaf": [1, 3], "model__max_features": [0.8]}
search = GridSearchCV(pipe, params, cv=KFold(5, shuffle=True, random_state=42), scoring="neg_mean_absolute_error", n_jobs=1)
search.fit(X_train, y_train)
pred = search.best_estimator_.predict(X_test)
print("Best params:", search.best_params_)
print("CV MAE:", -search.best_score_)
print("Test MAE:", mean_absolute_error(y_test, pred))
print("Test RMSE:", mean_squared_error(y_test, pred) ** 0.5)
print("Test R2:", r2_score(y_test, pred))
