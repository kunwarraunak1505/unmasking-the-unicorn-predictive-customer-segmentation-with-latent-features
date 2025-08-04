import pandas as pd
import numpy as np
from sklearn.decomposition import PCA
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
import matplotlib.pyplot as plt

# Generate synthetic customer data
np.random.seed(42)
n_customers = 100
data = {
    'transaction_value': np.random.uniform(10, 1000, n_customers),
    'purchase_frequency': np.random.poisson(3, n_customers),
    'website_visits': np.random.poisson(10, n_customers),
    'average_order_value': np.random.uniform(50, 500, n_customers)
}
df = pd.DataFrame(data)

# Preprocess the data
scaler = StandardScaler()
scaled_data = scaler.fit_transform(df)

# Apply PCA to reduce dimensionality and extract latent features
pca = PCA(n_components=2) # Choosing 2 components for visualization
latent_features = pca.fit_transform(scaled_data)

# Apply KMeans clustering to identify customer segments
kmeans = KMeans(n_clusters=3, random_state=42) # Choosing 3 clusters as an example
df['segment'] = kmeans.fit_predict(latent_features)

# Visualize the segments
plt.figure(figsize=(8, 6))
plt.scatter(latent_features[:, 0], latent_features[:, 1], c=df['segment'], cmap='viridis')
plt.xlabel('Principal Component 1')
plt.ylabel('Principal Component 2')
plt.title('Customer Segmentation using Latent Features')
plt.show()

# Analyze segment characteristics (example)
print(df.groupby('segment').agg({'transaction_value': 'mean', 'purchase_frequency': 'mean'}))

#Further analysis and model refinement would be needed for a real-world application.  This is a basic example.  Error handling and more robust techniques should be implemented in a production environment.