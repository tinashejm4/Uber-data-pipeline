from fastapi import FastAPI, Response
import pandas as  pd
import datetime

app = FastAPI()

def to_time(date_str):
	date_format = '%Y-%m-%d%H:%M:%S'

	date_obj = datetime.datetime.strptime(date_str, date_format)
	return date_obj

@app.get("/get-data/")
#gets daily data
def get_data():
	df = pd.read_csv("uber_data.csv")

	time_now = datetime.datetime.now()
	start_time = datetime.datetime(day = time_now.day, month = time_now.month, year = 2024, hour = 0, minute = 0, second=0)
	end_time = datetime.datetime(day = time_now.day, month = time_now.month, year = 2024, hour = 23, minute = 59, second=59)

	df["Datetime"] = (df["Date"] + df["Time"]).apply(to_time)

	filtered = df[(df['Datetime'] >= start_time) & (df['Datetime'] <= end_time)]

	print(filtered.head())
	
	a = filtered.head().to_json(orient='records', lines=True)

	return Response(content=a, media_type="application/json")