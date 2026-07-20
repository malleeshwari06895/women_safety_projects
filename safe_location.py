import math

# Your current location
user_latitude = 17.385
user_longitude = 78.4867


# Safe locations database
safe_locations = [
    {
        "name": "Nearby Police Station",
        "type": "Police Station",
        "latitude": 17.3900,
        "longitude": 78.4800
    },
    {
        "name": "City Hospital",
        "type": "Hospital",
        "latitude": 17.3800,
        "longitude": 78.4900
    },
    {
        "name": "Nearby Fire Station",
        "type": "Fire Station",
        "latitude": 17.3880,
        "longitude": 78.4820
    }
]


# Calculate distance between two locations
def calculate_distance(lat1, lon1, lat2, lon2):

    distance = math.sqrt(
        (lat2 - lat1) ** 2 +
        (lon2 - lon1) ** 2
    )

    # Convert approximately to kilometers
    distance_km = distance * 111

    return round(distance_km, 2)


# Find the nearest safe location
def find_nearest_safe_location():

    nearest_location = None
    shortest_distance = float("inf")

    for location in safe_locations:

        distance = calculate_distance(
            user_latitude,
            user_longitude,
            location["latitude"],
            location["longitude"]
        )

        print(
            f"{location['name']} "
            f"({location['type']}) - "
            f"{distance} km away"
        )

        if distance < shortest_distance:

            shortest_distance = distance
            nearest_location = location

    print("\n" + "=" * 40)
    print("NEAREST SAFE LOCATION")
    print("=" * 40)

    print("Name:", nearest_location["name"])
    print("Type:", nearest_location["type"])
    print("Distance:", shortest_distance, "km")
    print("Latitude:", nearest_location["latitude"])
    print("Longitude:", nearest_location["longitude"])


# Run the program
find_nearest_safe_location()