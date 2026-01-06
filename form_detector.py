import requests
from bs4 import BeautifulSoup

url = input("URL: ")
soup = BeautifulSoup(requests.get(url).text, "html.parser")

forms = soup.find_all("form")
print("Forms found:", len(forms))
