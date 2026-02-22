import pandas as pd
import os
import numpy as np
from scipy.spatial import KDTree
from django.conf import settings

class FuelDataService:
    def __init__(self):
        self.df = None
        self.tree = None
        self.coordinates = None

    def load_data(self):
        file_path = os.path.join(
            settings.BASE_DIR,
            "route",
            "data",
            "fuel_prices_enriched.csv"
        )

        self.df = pd.read_csv(file_path)

        # Drop rows without coordinates
        self.df = self.df.dropna(subset=["Latitude", "Longitude"])

        self.coordinates = list(zip(
            self.df["Latitude"],
            self.df["Longitude"]
        ))

        self.tree = KDTree(self.coordinates)

    def find_nearby_stations(self, lat, lon, radius_miles=50):
        """
        Returns stations within radius
        """
        # Approximate conversion:
        # 1 degree ≈ 69 miles
        radius_degrees = radius_miles / 69

        indexes = self.tree.query_ball_point([lat, lon], r=radius_degrees)

        return self.df.iloc[indexes]
        

fuel_service = FuelDataService()