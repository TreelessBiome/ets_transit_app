from flask import Flask
from google.transit import gtfs_realtime_pb2
import requests

app = Flask(__name__)


@app.route('/')
def hello_world():  # put application's code here
    return 'Hello World!'


@app.route('/fetch_location/<route>')
def fetch_location(route):

    # 1. Fetch the live .pb file from ETS
    url = "http://gtfs.edmonton.ca/TMGTFSRealTimeWebService/Vehicle/VehiclePositions.pb"
    response = requests.get(url)

    # 2. Parse the binary data
    feed = gtfs_realtime_pb2.FeedMessage()
    feed.ParseFromString(response.content)
    with open("vehicle_positions.txt", "w") as f:
        f.write(str(feed.entity))
    route_list = []
    for entity in feed.entity:
        if entity.HasField('vehicle') and entity.vehicle.trip.route_id == route:
            print(f"Bus Route ID: {entity.vehicle.trip.route_id}")
            print(f"Bus Route ID: {entity.vehicle.vehicle.license_plate}")
            print(f"Bus ID: {entity.id}")
            print(f"Latitude: {entity.vehicle.position.latitude}")
            print(f"Longitude: {entity.vehicle.position.longitude}")
            route_list.append(entity.id)
    return route_list

@app.route('/fetch_static_route_data')
def fetch_static():
    url = "https://data.edmonton.ca/api/v3/views/ctwr-tvrd/export.csv?cacheBust=1776703021&accessType=DOWNLOAD"

    response = requests.get(url)










if __name__ == '__main__':

    app.run()

