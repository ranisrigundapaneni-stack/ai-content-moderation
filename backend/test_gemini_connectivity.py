import os, json, requests
from dotenv import load_dotenv

load_dotenv()
key = os.getenv('GEMINI_API_KEY')
url = f"https://generativelanguage.googleapis.com/v1/models/gemini-2.0-flash?key={key}"
try:
    resp = requests.get(url, timeout=10)
    print('Status:', resp.status_code)
    print('Body (first 500 chars):', resp.text[:500])
except Exception as e:
    print('Exception:', e)
