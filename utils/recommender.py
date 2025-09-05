import pandas as pd
from sklearn.cluster import KMeans

def cluster_songs(df, n_clusters=5):
    features = ['danceability', 'energy', 'popularity']
    kmeans = KMeans(n_clusters=n_clusters, random_state=42)
    df['cluster'] = kmeans.fit_predict(df[features])
    return df

def recommend_by_cluster(history_ids, df):
    history_clusters = df[df['song_id'].isin(history_ids)]['cluster']
    if history_clusters.empty:
        return df.sample(5)
    target_cluster = history_clusters.mode()[0]
    recommendations = df[df['cluster'] == target_cluster]
    return recommendations.sample(min(5, len(recommendations)))