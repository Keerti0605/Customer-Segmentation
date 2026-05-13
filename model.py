from sklearn.cluster import KMeans

def train_kmeans(x, n_clusters=5):
    kmeans = KMeans(n_clusters=n_clusters, init='k-means++', random_state=42)
    y = kmeans.fit_predict(x)
    return kmeans, y


def calculate_wcss(x, max_clusters=10):
    wcss = []
    for i in range(1, max_clusters+1):
        kmeans = KMeans(n_clusters=i, init='k-means++', random_state=42)
        kmeans.fit(x)
        wcss.append(kmeans.inertia_)
    return wcss