import os 
import pandas as pd 
import numpy as np 
import requests
from dotenv import load_dotenv
from sodapy import Socrata
import io

load_dotenv()

APP_TOKEN = os.getenv("SODA_APP_TOKEN")
headers = {"X-App-Token": APP_TOKEN, "Accept": "text/csv"}
try:
# The token is in the headers, so remove the 'app_token' parameter from the URL.
    response = requests.get(
        "https://data.cityofnewyork.us/api/v3/views/4b4i-vvec/query.csv?pageNumber=1&pageSize=10&query=SELECT%20*%20WHERE%20%60vendorid%60%3D2", 
        headers=headers)    
    response.raise_for_status() # Check for errors like 403 (Forbidden/Bad Token)
    
    test_df = pd.read_csv(io.StringIO(response.text))
    
    print("✅ SUCCESS: Connection verified! Sample Data:")
    print(test_df)

except requests.exceptions.HTTPError as e:
    print(f"\n❌ FAILURE: HTTP Error encountered. Code: {e.response.status_code}")
    print("This often means the token is invalid or the URL is wrong.")
    
except Exception as e:
    print(f"\n❌ FAILURE: An unexpected error occurred: {e}")


