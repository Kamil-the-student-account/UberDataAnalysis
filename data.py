import kagglehub
import pandas as pd
import numpy as np
import os

kaggle_path = kagglehub.dataset_download("yasserh/uber-fares-dataset") # Path to dataset
dir_list = os.listdir(kaggle_path)

dataframe = pd.DataFrame()

for file in dir_list:
    if file.endswith(".csv"):
        dataframe = pd.read_csv(os.path.join(kaggle_path, file))

if not dataframe.empty:

    def show_attributes():
        data_cols = dataframe.columns.to_numpy()
        for item in data_cols:
            print(item)

    def count_distance(*args, **kwargs):

        R: int = 6371

        lat1 = np.radians(dataframe["pickup_latitude"])
        lon1 = np.radians(dataframe["pickup_longitude"])
        lat2 = np.radians(dataframe["dropoff_latitude"])
        lon2 = np.radians(dataframe["dropoff_longitude"])

        a = np.sin((lat2 - lat1)/2 ) ** 2 + np.cos(lat1) * np.cos(lat2) * np.sin((lon2- lon1)/2) ** 2
        dataframe["distance"] = 2 * R * np.arcsin(np.sqrt(a))

    def delete_extremes_distances(min_km: float = 1, max_km: float = 100):
        count_distance()
        return dataframe[dataframe["distance"].between(min_km, max_km)]

    def sort_distance(start: float = 1, end: float = 100, chunks: int = 10):
        filtered = delete_extremes_distances(min_km = start, max_km = end)
        chunk_val = np.floor( (end - start) / chunks)

        distance_sorted = []

        for chunk_number in range(1, chunks + 1):

            # chunk is a range between start + (chunk_number  - 1)* chunk_val and start + (chunk_number)* chunk_val
            # where chunk_val = (end - start)/chunks
            chunk_start = start + (chunk_number - 1)*chunk_val
            chunk_end = start + (chunk_number)*chunk_val

            distance_sorted.append( filtered[filtered["distance"].between( chunk_start, chunk_end )] )
        return distance_sorted

    def count_average_km_cost(start = 1, end = 100, chunks = 10):
        sorted_distance = sort_distance( start, end, chunks)
        average_key_cost = []

        for item in sorted_distance:
            average = (item["fare_amount"] / item["distance"]).mean()
            average_key_cost.append(average)

        return average_key_cost
