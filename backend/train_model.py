import pandas as pd
import joblib
from pathlib import Path

from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

BASE_DIR = Path(__file__).resolve().parent

# -----------------------------
# Load Dataset
# -----------------------------

df = pd.read_csv(BASE_DIR / "Mall_Customers.csv")

# Select features
X = df[['Age', 'Annual Income (k$)', 'Spending Score (1-100)']]

# -----------------------------
# Feature Scaling
# -----------------------------

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# -----------------------------
# Train K-Means Model
# -----------------------------

kmeans = KMeans(
    n_clusters=5,
    random_state=42,
    n_init=10
)

kmeans.fit(X_scaled)
print("\nCluster Centers (Scaled Data):")
print(kmeans.cluster_centers_)

# Original values (more meaningful)
centers = scaler.inverse_transform(kmeans.cluster_centers_)

print("\nCluster Centers (Original Scale):")
print(centers)

joblib.dump(kmeans, BASE_DIR / "model.pkl")
joblib.dump(scaler, BASE_DIR / "scaler.pkl")

print("\nSaved model to:", BASE_DIR / "model.pkl")
print("Saved scaler to:", BASE_DIR / "scaler.pkl")