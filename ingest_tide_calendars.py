import httpx
import asyncio
import sys
API_URL = "https://ocean-library.spc.int/library/documents/"  # Replace with your actual API endpoint
API_TOKEN = ""
YEAR_ID = 5
DOCUMENT_TYPE_ID = 1

async def fetch_country_map():
	async with httpx.AsyncClient() as client:
		resp = await client.get("https://ocean-library.spc.int/library/countries/")
		resp.raise_for_status()
		countries = resp.json()
		# Build a map: code -> id
		return {c["value"]: c["id"] for c in countries}

def get_country_id(country_code, country_map):
	return country_map.get(country_code, 0)

async def post_first_document():
    import pandas as pd
    df = pd.read_csv("tide_calendar_upload.csv")
    country_map = await fetch_country_map()
    for idx, row in df.iterrows():
        title = row["Title"]
        country_code = row["3-LetterCountrycode"]
        pdf_name = row["pdf_name"]
        # Handle missing or NaN pdf_name
        if not isinstance(pdf_name, str) or not pdf_name or pdf_name == 'nan':
            continue
        pdf_path = f"tide_calendars/{pdf_name}"
        png_name = pdf_name.replace('.pdf', '.png')
        png_path = f"tide_calendars/{png_name}"
        country_id = get_country_id(country_code, country_map)

        headers = {
            "x-token": API_TOKEN,
            "accept": "application/json"
        }
        files = {
            "title": (None, title),
            "country_id": (None, str(country_id)),
            "document_type_id": (None, str(DOCUMENT_TYPE_ID)),
            "year_id": (None, str(YEAR_ID)),
            "image": (png_name, open(png_path, "rb"), "image/png"),
            "pdf": (pdf_name, open(pdf_path, "rb"), "application/pdf"),
        }
        print("POST to:", API_URL)
        print("Headers:", headers)
        print(files)
        for k, v in files.items():
            if v[0] is None:
                print(f"  {k}: {v[1]}")
            else:
                print(f"  {k}: filename={v[0]}, mimetype={v[2]}")
        async with httpx.AsyncClient() as client:
            response = await client.post(API_URL, headers=headers, files=files)
            print(response.status_code, response.text)
        # continue to next record


if __name__ == "__main__":
	asyncio.run(post_first_document())
# Read the tide_calendar_upload.csv file and print its contents
import pandas as pd

def read_tide_calendar_csv(csv_path='tide_calendar_upload.csv'):
	df = pd.read_csv(csv_path)
	print(df)

if __name__ == "__main__":
	read_tide_calendar_csv()
