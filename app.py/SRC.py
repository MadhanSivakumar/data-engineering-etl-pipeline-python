from fastapi import FastAPI
import datetime

app = FastAPI(title="Data Engineering ETL Pipeline API")

def extract():
    return {"data": "Extracted data from source"}

def transform(data):
    return {"data": "Transformed data"}

def load(data):
    return {"data": "Loaded into database"}

@app.get("/")
def home():
    return {"message": "ETL Pipeline Running"}

@app.get("/run-etl")
def run_etl():
    extracted = extract()
    transformed = transform(extracted)
    loaded = load(transformed)

    return {
        "status": "ETL Pipeline Completed",
        "steps": [
            "Data Extracted",
            "Data Transformed",
            "Data Loaded into Database"
        ],
        "timestamp": str(datetime.datetime.now())
    }