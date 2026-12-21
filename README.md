# Airport Distance 

#### Video Demo: ...

#### Description:

#### What it does
Airport Distance asks for two airports by their IATA codes, such as `TPE` or `JFK`. Tux the penguin then tells you how far apart the two airports are, in miles. The program also creates a world map and saves it with a dot on the departure airport, a dot on the destination airport, and the great-circle route between them. 

#### How to run it
The first run needs an internet connection to download the map data. On a Mac you may need to run **Install Certificates.command** (in your Python folder under Applications) first.

1. Install the required libraries and start the program:
    ```
    python3 -m pip install -r requirements.txt
    python3 project.py
    ```
2. Type two IATA codes, one at a time. Lowercase works too, and an invalid code just asks you again. 
3. Then Tux the penguin tells you the distance, and a map named after the two codes (for example, `JFK_to_NRT.png`) is saved in the project folder.

#### The data
The data (airports.csv) comes from public Kaggle dataset [World Airport Network](https://www.kaggle.com/datasets/edudev-commons-org/world-airport-network) by Samyakraj Bayar and Edudev Commons. 

I only wanted those airports that have an IATA code, so I deleted every airport whose IATA code was `\N` (unassigned). I also kept only the six columns the program needs: `iata`, `name`, `city`, `country`, `latitude` and `longitude`.

#### Files
- `project.py`: the main program
- `test_project.py`: tests for `is_valid_IATA`, `get_latitude_and_longtitude` and `flight_distance`, using pytest
- `airports.csv`: the cleaned dataset, with 6,072 airports and 6 columns (`iata`, `name`, `city`, `country`, `latitude`, `longitude`)
- `requirements.txt`: the libraries to install with pip

#### How the code works
- **`get_code()`**: asks the user for an IATA code. `main` calls it twice, once for the departure and once for the destination. If the code is invalid, it shows an error message and asks again until the user enters a valid code. It then returns that airport's row.
- **`is_valid_IATA()`**: checks whether a code is in `airports.csv`. If it is, it returns the airport's row; if not, it raises `InvalidCode`, my own error, which inherits from `ValueError`.
- **`get_latitude_and_longtitude()`**: takes an airport's row and returns its latitude and longitude as numbers.
- **`flight_distance()`**: calculates the great-circle distance between the departure and the destination, in miles, using the haversine formula.
- **`draw_the_map()`**: draws a world map with matplotlib and cartopy, including coastlines, country borders and coloured land and ocean. It puts a blue dot on the departure and a yellow dot on the destination, then draws a red line between them. The map is saved as `[departure]_to_[destination].png`.

#### Design choices
I chose this project because I have flown a lot this year, and I became curious about which airport each IATA code stands for, and where it is.

I also think cowsay is very cute, so I wanted to include its Tux character in my project. Tux needed something to say, so I made him tell users how many miles they would fly from one airport to the other.

I chose matplotlib for the map because I haven't learned HTML yet, and I didn't want users to have to open an external window to see the map. I had also used matplotlib before, in a project for a Johns Hopkins University course, to create figures. The map is saved as a PNG file named after the two IATA codes.

I chose to calculate the distance instead of checking for direct flights, because the newest available direct-flight data is from 2014. That data is quite old, so I decided to calculate the distance myself.

I made my own `InvalidCode` error because it makes it clearer that the problem is an invalid IATA code, rather than a general `ValueError`.

#### Future ideas
- Let users search by country or city, so they can find an airport even if they don't know its IATA code.
- Animate the line on the map, like the moving plane on an in-flight map. 
