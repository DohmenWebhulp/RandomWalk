import pandas as pd
import numpy as np
import kagglehub

# Download latest version
path = kagglehub.dataset_download("steve1215rogg/e-commerce-dataset")

print("Path to dataset files:", path)

e_com_data = pd.read_csv("ecommerce_dataset_updated.csv")
sorted = e_com_data.sort_values("Price (Rs.)", ascending = False)
print(e_com_data.head(10))
print(e_com_data.info())
print(e_com_data.describe())
print(e_com_data["Final_Price(Rs.)"].sum())