from project import is_valid_IATA, InvalidCode, get_latitude_and_longtitude, flight_distance
import pytest

def test_is_valid_IATA():
    assert is_valid_IATA("JFK")["name"] == "John F Kennedy International Airport"
    assert is_valid_IATA("KEF")["name"] == "Keflavik International Airport" 
    
def test_invalid_IATA():
    with pytest.raises(InvalidCode):
        is_valid_IATA("XYZ")
        
    with pytest.raises(InvalidCode):
        is_valid_IATA("ZZZ")
        
    with pytest.raises(InvalidCode):
        is_valid_IATA("jfk")
        
def test_get_latitude_and_longtitude():
    assert get_latitude_and_longtitude(is_valid_IATA("CHS")) == (32.8986, -80.0405)
    assert get_latitude_and_longtitude(is_valid_IATA("OBN")) == (56.4635, -5.3997)
    assert get_latitude_and_longtitude(is_valid_IATA("JFK")) == (40.6398,-73.7789)
    
def test_flight_distance():
    assert round(flight_distance(32.8986, -80.0405, 56.4635, -5.3997)) == 3790
    assert round(flight_distance(40.6398,-73.7789, 32.8986, -80.0405)) == 637
    assert flight_distance(25.0777, 121.233, 25.0777, 121.233) == 0