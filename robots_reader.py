import requests

url = input("Site URL (no /): ")
robots = requests.get(url + "/robots.txt")

print(robots.text)
