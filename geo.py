from geopy.geocoders import Nominatim
def get_location_name(latitude, longitude):
    geolocator = Nominatim(user_agent="my_app")
    location = geolocator.reverse(f"{latitude}, {longitude}")
    return location.address

# instead of 41 and 70 use your own latitude and longitude
print(get_location_name(41, 70))