import joblib
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import FunctionTransformer
from sklearn.ensemble import RandomForestRegressor
from sklearn.datasets import fetch_california_housing
# Load the California housing dataset
data = fetch_california_housing()
X, y = data.data, data.target
# Define a custom transformer to compute the ratio of two features
def column_ratio(X):
    return X[:, 0] / (X[:, 1] + 1e-10)  # Avoid division by zero
# Create a pipeline that includes the custom transformer and a random forest regressor
pipeline = Pipeline([
    ('ratio', FunctionTransformer(column_ratio, validate=False)),
    ('model', RandomForestRegressor(n_estimators=100, random_state=42))
])
# Fit the pipeline to the data
pipeline.fit(X, y)
# Save the trained model to a file

joblib.dump(pipelineg, "my_california_housing_model.pkl")

import joblib
[...] # import KMeans, BaseEstimator, TransformerMixin, rbf_kernel, etc.
def column_ratio(X): [...]
def ratio_name(function_transformer, feature_names_in): [...]
class ClusterSimilarity(BaseEstimator, TransformerMixin): [...]
final_model_reloaded = joblib.load("my_california_housing_model.pkl")
new_data = [...] # some new districts to make predictions for
predictions = final_model_reloaded.predict(new_data)