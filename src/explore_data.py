import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("../data/creditcard.csv")
df_clean = df.drop_duplicates()
df = df_clean

