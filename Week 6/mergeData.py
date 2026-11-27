import pandas as pd

firstHalf = pd.read_csv("Data/dupeActivities.csv")
secondHalf = pd.read_csv("Data/modernbert_english_mood.csv")

merged = pd.merge(firstHalf, secondHalf, 
                on = ["track_id", "track_artist", "track_name"],
                how = 'left')

merged.to_csv("Data/finalLabels.csv", index = False)
    