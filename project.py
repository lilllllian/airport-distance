import csv
import math
import cowsay
import matplotlib.pyplot as plt
import cartopy.crs as ccrs
import cartopy.feature as cfeature

# Creata own error for codes that aren't in the data(itat in airports.csv)
# It inherits from ValueError, so it behaves like any other ValueError
class InvalidCode(ValueError):
    """Raised when the users enters a code isn't a valid IATA airport code."""
    pass

def main():
    # Ask for both airports; each call keeps asking until the code is valid
    departure = get_code("Where's your departure(Please enter IATA code)? ")
    destination = get_code("Where's your destination(Please enter IATA code)? ")
    
    # Pull the coordinates out of each airport's row  
    dep_lat, dep_long = get_latitude_and_longtitude(departure) 
    des_lat, des_long = get_latitude_and_longtitude(destination) 
        
    distance = flight_distance(dep_lat, dep_long, des_lat, des_long)
    print(distance)
    cowsay.tux(f"✈️  Distance [{departure["iata"]} -> {destination["iata"]}] is {distance:,.0f} miles!!")
    draw_the_map(dep_lat, dep_long, des_lat, des_long)
    plt.savefig(f"{departure["iata"]}_to_{destination["iata"]}.png")
    
def get_code(prompt):
    """
    Ask the user for an IATA code until they enter a valid one

    :param prompt: The question shown to the user
    :type prompt: str
    :return: The airport's row from airports.csv
    :rtype: dict (from is_valid_IATA) 
    """
    while True: 
        try:
            # Ask once per round; strip spaces and acccept lowercase input
            airport = is_valid_IATA(input(prompt).strip().upper())
            return airport
        except InvalidCode as e: 
            # Show the wrong code, then loop and ask again          
            print(e)
    
def is_valid_IATA(d):
    """
    Find an airport by its IAIA code

    :param d: An uppercase IATA code 
    :type d: str
    :raise InvalidCode: If no airport in airports.csv has that code
    :return: The matching airport's row (iata, name, city, country, latitude, longitude)
    :rtype: dict
    """
    with open ("airports.csv") as file:
        reader = csv.DictReader(file)
        for row in reader:
            if row["iata"] == d:
                return row
        raise InvalidCode(f"{d} is NOT a valid IATA code")
    
def get_latitude_and_longtitude(d):
    """
    Get an airport's coordinates as numbers
    
    :param d: An airport's row from airports.csv
    :type d: dict
    :return: The latitude and longitude, in degrees
    :rtype: tuple[float, float] (a type description use square brackets)
    """
    # CSV values are text, so convert them to floats to calculate
    return float(d["latitude"]), float(d["longitude"])
    
        
def flight_distance(d1_lat, d1_long, d2_lat, d2_long):
    """
    Calculate the great-circle distance between two points (haversine formula)

    :param d1_lat: Latitude of the first point, in degrees
    :param d1_long: Longitude of the first point, in degrees
    :param d2_lat: Latitude of the second point, in degrees
    :param d2_long: Longitude of the second point, in degrees
    :return: The distance in miles
    :rtype: float
    """
    # Convert from degrees to radians beacause sin and cos use radians 
    del_lat = math.radians(d1_lat - d2_lat)
    del_long = math.radians(d1_long - d2_long)
    R = 3958.8 # Earth's mean radius in miles
    
    # Haversine formula: a = sin²(Δlat/2) + cos(lat1)·cos(lat2)·sin²(Δlong/2)
    a = math.sin(del_lat/2) ** 2 + math.cos(math.radians(d1_lat)) * math.cos(math.radians(d2_lat)) * math.sin(del_long/2) ** 2
    
    # c is the angle between the two points, seen from the Earth's centre
    c = 2 * math.asin(math.sqrt(a))

    return R * c

def draw_the_map(d1_lat, d1_long, d2_lat, d2_long):
    # plt.axes(...) creates a drawing area, called ax
    # projection=Robinson() chooses how to flatten the round Erath onto a rectangle
    ax = plt.axes(projection=ccrs.Robinson())
    ax.set_global()
    ax.coastlines()
    
    # add_feature adds a ready-made map layer. Run it again and look
    ax.add_feature(cfeature.LAND, facecolor="lightgray")
    ax.add_feature(cfeature.OCEAN, facecolor="lightblue")
    ax.add_feature(cfeature.BORDERS, linewidth=0.25)
    
    # Put a dot on Departure and Destination
    ax.plot(d1_long, d1_lat, "o", color="#7182fd", transform=ccrs.PlateCarree())
    ax.plot(d2_long, d2_lat, "o", color="#f3dd7a", transform=ccrs.PlateCarree())
    
    # Drwa a line between them
    ax.plot([d1_long, d2_long], [d1_lat, d2_lat], color="#de4352", transform=ccrs.Geodetic())
    
    
if __name__ == "__main__":
    main()