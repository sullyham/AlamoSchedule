import requests
import json
api_url = "https://drafthouse.com/s/mother/v2/schedule/featured/dc-metro-area"
dynamic_url = "https://drafthouse.com/s/mother/v2/schedule/presentation/dc-metro-area/"
response = requests.get(api_url)
data = response.json()
presentation_names = []
presentation_ids = []
#get amount of presentations
number_present = len(data["data"]["presentations"])
#put all of the presentations in a python list
for i in range(number_present):
    presentation_names.append(data["data"]["presentations"][i]["slug"])

for i in range(number_present):
    r = requests.get(dynamic_url + presentation_names[i]).json()
    presentation_ids.append(r["data"]["sessions"][1]["sessionId"])



