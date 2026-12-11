import pytest

from main import main
from main import get_info
from main import get_details

def test_starwars_character(capsys):
    # Call to the function
    # We also check that entering a bit of the name will also find the character
    main(["main.py","starwars","character","chew"])

    # Capture the output printed out in the terminal by main()
    single = capsys.readouterr()

    # Assert if Chewbacca is in the printed output in the terminal
    assert single.out == (
        "Name: Chewbacca\n"
        "Height: 228\n"
        "Mass: 112\n"
        "Hair_Color: brown\n"
        "Skin_Color: unknown\n"
        "Eye_Color: blue\n"
        "Birth_Year: 200BBY\n"
        "Gender: male\n"
        "Homeworld: Kashyyyk\n"
        "Films: A New Hope | The Empire Strikes Back | Return of the Jedi | Revenge of the Sith\n"
        "Species: Wookie\n"
        "Vehicles: AT-ST\n"
        "Starships: Millennium Falcon | Imperial shuttle\n"
        "Created: 2014-12-10T16:42:45.066000Z\n"
        "Edited: 2014-12-20T21:17:50.332000Z\n"
        "Url: https://swapi.dev/api/people/13/\n"
    )

def test_starwars_all(capsys):
    # Call to the function
    main(["main.py","starwars","planet","all"])

    # Capture the output printed out in the terminal by main()
    all = capsys.readouterr()

    # Assert if the output matches with what it should match
    assert all.out == (
    "Alderaan | Aleen Minor | Bespin | Bestine IV | Cato Neimoidia | Cerea | Champala | Chandrila | Corellia | Coruscant | Dagobah | Dantooine | Dathomir | Dorin | Endor | Eriadu | Felucia | Geonosis | Glee Anselm | Haruun Kal | Hoth | Iktotch | Iridonia | Kamino | Kashyyyk | Malastare | Mon Cala | Mustafar | Mygeeto | Naboo | Nal Hutta | Ord Mantell | Polis Massa | Quermia | Rodia | Ryloth | Saleucami | Socorro | Stewjon | Sullust | Tatooine | Tholoth | Toydaria | Trandosha | Troiken | Tund | Utapau | Vulpter | Yavin IV | unknown\n"
    )

# ===== SIMULATE REQUEST TO API =========

def fake_get_info(monkeypatch):

    # Create a class which instance will simulate an API response
    class FakeResponse:
        def __init__(self, status_code, data):
            self.status_code = status_code
            self.data = data

        def json(self):
            return self.data

    # Response data
    data_chewbacca = {
        "name": "Chewbacca", 
        "height": "228", 
        "mass": "112", 
        "hair_color": "brown",
        "skin_color": "unknown",
        "eye_color": "blue",
        "birth_year": "200BBY", 
        "gender": "male",
        "homeworld": "https://swapi.dev/api/planets/14/", 
        "films": [
            "https://swapi.dev/api/films/1/", 
            "https://swapi.dev/api/films/2/", 
            "https://swapi.dev/api/films/3/", 
            "https://swapi.dev/api/films/6/"
        ], 
        "species": [
            "https://swapi.dev/api/species/3/"
        ], 
        "vehicles": [
            "https://swapi.dev/api/vehicles/19/"
        ], 
        "starships": [
            "https://swapi.dev/api/starships/10/", 
            "https://swapi.dev/api/starships/22/"
        ], 
        "created": "2014-12-10T16:42:45.066000Z", 
        "edited": "2014-12-20T21:17:50.332000Z", 
        "url": "https://swapi.dev/api/people/13/"
    }

    data_planet_14 = {
        "name": "Kashyyyk"
    }
    data_film_1 = {
        "title": "A New Hope"
    }
    data_film_2 = {
        "title": "The Empire Strikes Back"
    }
    data_film_3 = {
        "title": "Return of the Jedi"
    }
    data_film_6 = {
        "title": "Revenge of the Sith"
    }
    data_specie_3 = {
        "name": "Wookie"
    }
    data_vehicle_19 = {
        "name": "AT-ST"
    }
    data_starship_10 = {
        "name": "Millennium Falcon"
    }
    data_starship_22 = {
        "name": "Imperial shuttle"
    }

    # Function that will replace the original "requests.get()"
    # requests.get() uses "url" and "timeout" arguments, so we include them
    def fake_get(url, timeout):
        if url == "https://swapi.dev/api/people/13/":
            return fake_response
        if url == "https://swapi.dev/api/planets/14/":
            return FakeResponse(200, data_planet_14)
        if url == "https://swapi.dev/api/films/1/":
            return FakeResponse(200, data_film_1)
        if url == "https://swapi.dev/api/films/2/":
            return FakeResponse(200, data_film_2)
        if url == "https://swapi.dev/api/films/3/":
            return FakeResponse(200, data_film_3)
        if url == "https://swapi.dev/api/films/6/":
            return FakeResponse(200, data_film_6)
        if url == "https://swapi.dev/api/species/3/":
            return FakeResponse(200, data_specie_3)
        if url == "https://swapi.dev/api/vehicles/19/":
            return FakeResponse(200, data_vehicle_19)
        if url == "https://swapi.dev/api/starships/10/":
            return FakeResponse(200, data_starship_10)
        if url == "https://swapi.dev/api/starships/22/":
            return FakeResponse(200, data_starship_22)

        raise ValueError("URL not simulated")

    # Instance created from the class above simulating the API response for Chewbacca
    fake_response = FakeResponse(200, data_chewbacca)

    # We replace the request.get() function for the fake function above
    # because we want the replacement function to return an object similar 
    # to the one returned by the API
    monkeypatch.setattr(
        # main is the name of the module
        "main.requests.get",
        fake_get
    )


def test_starwars_random(monkeypatch, capsys):
    #==== TEST RANDOMNESS ======
    # Function that will always returns Chewbacca
    def choose_chewbacca(names):
        return "Chewbacca"

    # First we replace the random.choice function in the main() function of my file
    # Otherwise the replacement won't happen when we call the function to test
    monkeypatch.setattr(
        "main.random.choice",
        choose_chewbacca
        # or lambda names: "Chewbacca" and remove def elegir_chewbacca
    )

    # Call to the function. Now the choose_chewbacca function runs instead of random.choice 
    main(["main.py","starwars","character","random"])

    # Capture the output printed out in the terminal by main()
    random_capture = capsys.readouterr()

    # Assert if "Chewbacca" is in the printed output in the terminal
    assert "Chewbacca" in random_capture.out
    # Assert all details are ok
    assert random_capture.out == (
        "Name: Chewbacca\n"
        "Height: 228\n"
        "Mass: 112\n"
        "Hair_Color: brown\n"
        "Skin_Color: unknown\n"
        "Eye_Color: blue\n"
        "Birth_Year: 200BBY\n"
        "Gender: male\n"
        "Homeworld: Kashyyyk\n"
        "Films: A New Hope | The Empire Strikes Back | Return of the Jedi | Revenge of the Sith\n"
        "Species: Wookie\n"
        "Vehicles: AT-ST\n"
        "Starships: Millennium Falcon | Imperial shuttle\n"
        "Created: 2014-12-10T16:42:45.066000Z\n"
        "Edited: 2014-12-20T21:17:50.332000Z\n"
        "Url: https://swapi.dev/api/people/13/\n"
    )

def test_api_request(monkeypatch):
    # Call to the above created function that
    # replaces response.get() for the object of the class
    # that gives the Chewbacca API response
    fake_get_info(monkeypatch)

    # Call to the function in the module, which makes the
    # response.get() call but actually returns the data of Chewbacca
    # because inside get_info we return fake_response.json()
    # and we save it in a variable 
    api_response = get_info("https://swapi.dev/api/people/13/")

    # Assert that the variable keeps the dictionary from the object of the class
    # FakeResponse that we created in the fake_get_info function
    assert api_response["name"] == "Chewbacca"
    assert api_response == {
        "name": "Chewbacca", 
        "height": "228", 
        "mass": "112", 
        "hair_color": "brown",
        "skin_color": "unknown",
        "eye_color": "blue",
        "birth_year": "200BBY", 
        "gender": "male",
        "homeworld": "https://swapi.dev/api/planets/14/", 
        "films": [
            "https://swapi.dev/api/films/1/", 
            "https://swapi.dev/api/films/2/", 
            "https://swapi.dev/api/films/3/", 
            "https://swapi.dev/api/films/6/"
        ], 
        "species": [
            "https://swapi.dev/api/species/3/"
        ], 
        "vehicles": [
            "https://swapi.dev/api/vehicles/19/"
        ], 
        "starships": [
            "https://swapi.dev/api/starships/10/", 
            "https://swapi.dev/api/starships/22/"
        ], 
        "created": "2014-12-10T16:42:45.066000Z", 
        "edited": "2014-12-20T21:17:50.332000Z", 
        "url": "https://swapi.dev/api/people/13/"
    }

def test_get_details(monkeypatch):
    fake_get_info(monkeypatch)

    data_chewbacca = {
    "name": "Chewbacca", 
    "height": "228", 
    "mass": "112", 
    "hair_color": "brown",
    "skin_color": "unknown",
    "eye_color": "blue",
    "birth_year": "200BBY", 
    "gender": "male",
    "homeworld": "https://swapi.dev/api/planets/14/", 
    "films": [
        "https://swapi.dev/api/films/1/", 
        "https://swapi.dev/api/films/2/", 
        "https://swapi.dev/api/films/3/", 
        "https://swapi.dev/api/films/6/"
    ], 
    "species": [
        "https://swapi.dev/api/species/3/"
    ], 
    "vehicles": [
        "https://swapi.dev/api/vehicles/19/"
    ], 
    "starships": [
        "https://swapi.dev/api/starships/10/", 
        "https://swapi.dev/api/starships/22/"
    ], 
    "created": "2014-12-10T16:42:45.066000Z", 
    "edited": "2014-12-20T21:17:50.332000Z", 
    "url": "https://swapi.dev/api/people/13/"
}

    details = get_details(data_chewbacca)

    assert details["homeworld"] == "Kashyyyk"
    assert details["films"] == "A New Hope | The Empire Strikes Back | Return of the Jedi | Revenge of the Sith"
    assert details["species"] == "Wookie"
    assert details["vehicles"] == "AT-ST"
    assert details["starships"] == "Millennium Falcon | Imperial shuttle"


    
        


