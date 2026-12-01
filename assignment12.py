# AIML Practical Assignment No. 12
# Title: PCA and K-Means Clustering on Wine Dataset

# Step 1: Import required libraries
import numpy as np
import matplotlib.pyplot as plt

from sklearn.datasets import load_wine
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
from sklearn.metrics import adjusted_rand_score

# Step 2: Load Wine dataset
wine = load_wine()

X = wine.data
y = wine.target

print("Wine Dataset Loaded Successfully")
print("Original Dataset Shape:", X.shape)

# Step 3: Standardize the features
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

print("\nFeatures Standardized Successfully")

# Step 4: Apply PCA to reduce dimensions to 2
pca = PCA(n_components=2)
X_pca = pca.fit_transform(X_scaled)

print("\nPCA Applied Successfully")
print("Reduced Dataset Shape:", X_pca.shape)

# Display explained variance
print("\nExplained Variance Ratio:")
print(pca.explained_variance_ratio_)

total_variance = sum(pca.explained_variance_ratio_) * 100

print("Total Explained Variance:",
      total_variance, "%")

# Step 5: Apply K-Means clustering to PCA data
kmeans = KMeans(
    n_clusters=3,
    random_state=42,
    n_init=10
)

clusters = kmeans.fit_predict(X_pca)

print("\nK-Means Clustering Completed Successfully")

# Step 6: Calculate Silhouette Score
score = silhouette_score(X_pca, clusters)

print("\nSilhouette Score:", score)

# Step 7: Compare predicted clusters with actual labels
ari = adjusted_rand_score(y, clusters)

print("Adjusted Rand Index:", ari)

# Step 8: Visualize K-Means clusters
plt.figure(figsize=(8, 6))

plt.scatter(
    X_pca[:, 0],
    X_pca[:, 1],
    c=clusters,
    cmap='viridis',
    s=50
)

plt.xlabel("Principal Component 1")
plt.ylabel("Principal Component 2")
plt.title("K-Means Clustering after PCA")

plt.colorbar(label="Cluster")
plt.show()

# Step 9: Visualize actual Wine classes
plt.figure(figsize=(8, 6))

plt.scatter(
    X_pca[:, 0],
    X_pca[:, 1],
    c=y,
    cmap='viridis',
    s=50
)

plt.xlabel("Principal Component 1")
plt.ylabel("Principal Component 2")
plt.title("Actual Wine Classes after PCA")

plt.colorbar(label="Actual Class")
plt.show()

# Step 10: Final analysis
print("\nFinal Analysis:")
print("Original Features: 13")
print("Reduced Features: 2")
print("Total Explained Variance:", total_variance, "%")
print("Silhouette Score:", score)
print("Adjusted Rand Index:", ari)

print("\nExperiment Completed Successfully!")
