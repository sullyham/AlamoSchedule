import requests
from datetime import date
import json
theater_id = 1102
current_date = str(date.today())
#url to grab movie names
api_url = "https://drafthouse.com/s/mother/v2/schedule/featured/dc-metro-area"
#url to grab session id
dynamic_url = "https://drafthouse.com/s/mother/v2/schedule/presentation/dc-metro-area/"
#dictionary, for movie -> sessionid
movies = {}
#get all slugs, then for each slug, add each session id?
m = requests.get(api_url).json()
movie_range = len(m["data"]["presentations"])
for i in range(movie_range):
    movie_name = m["data"]["presentations"][i]["slug"]
    movies[movie_name] = []
    l = requests.get(dynamic_url + movie_name).json()
    for j in range(len(l["data"]["sessions"])):
        curr_session = l["data"]["sessions"][j]
        if curr_session["cinemaId"] == str(theater_id) and curr_session["businessDateClt"] == current_date:
         movies[movie_name].append(l["data"]["sessions"][j]["sessionId"])
session_id = -1
seat_url = "https://drafthouse.com/s/mother/v1/app/seats/1102/"
#iterate through each session_id for a given movie
#numberofSeats - seatsForSaleCount
total_seats = 0 #total seats today
taken_seats = 0 #taken seats today
for key in movies:
    if len(movies[key]) > 0:
        print(key)
        for i in range(len(movies[key])):
            session_id = movies[key][i]
            seat_req = requests.get(seat_url + session_id).json()
            print(seat_url + session_id)
            print("Session " + str(i + 1))

            t_seats = seat_req["data"]["seatingData"]["seatsForSaleCount"]
            seats = seat_req["data"]["seatingData"]["areas"][0]["numberOfSeats"]
            total_seats += seats
            taken_seats += t_seats
            print(str(seats - t_seats) + " / " + str(t_seats))

print(str(total_seats - taken_seats) + " / " + str(total_seats))
