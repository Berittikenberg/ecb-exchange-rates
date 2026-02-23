import requests
import zipfile
import io
import pandas as pd

DAILY_URL = "https://www.ecb.europa.eu/stats/eurofxref/eurofxref.zip"
HIST_URL = "https://www.ecb.europa.eu/stats/eurofxref/eurofxref-hist.zip"

def extract_zip(url):
    response = requests.get(url)
    # turn the downloaded bytes into a ZIP object
    z = zipfile.ZipFile(io.BytesIO(response.content))
    csv_name = z.namelist()[0]
    return pd.read_csv(z.open(csv_name))

def extract_daily():
    return extract_zip(DAILY_URL)

def extract_historical():
    return extract_zip(HIST_URL)
