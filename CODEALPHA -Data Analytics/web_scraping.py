import requests
from bs4 import BeautifulSoup

# User input
url = input("Enter the website URL: ").strip()

try:
    response = requests.get(url)
    response.raise_for_status()
except requests.exceptions.RequestException as e:
    print(f"Error fetching the URL: {e}")
    exit()

soup = BeautifulSoup(response.text, "html.parser")

# Extract all paragraph texts
paragraphs = [p.text.strip() for p in soup.find_all("p") if p.text.strip()]

if paragraphs:
    for i, para in enumerate(paragraphs[:10], 1):  # Show first 10 paragraphs
        print(f"{i}. {para}\n")
else:
    print("No paragraph text found on this page.")
