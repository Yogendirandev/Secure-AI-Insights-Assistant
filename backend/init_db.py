import pandas as pd
from sqlalchemy import create_engine
from config import DATA_PATH

engine = create_engine("sqlite:///movies.db")

movies = pd.read_csv(f"{DATA_PATH}/movies.csv")
viewers = pd.read_csv(f"{DATA_PATH}/viewers.csv")
watch = pd.read_csv(f"{DATA_PATH}/watch_activity.csv")

movies.to_sql("movies", engine, if_exists="replace", index=False)
viewers.to_sql("viewers", engine, if_exists="replace", index=False)
watch.to_sql("watch_activity", engine, if_exists="replace", index=False)

print("Database initialized")