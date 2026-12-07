import sys
import json
import random

import requests

def main():

    try:
        # Check user input
        user_input = sys.argv
        chosen_api = user_input[1]
        if len(user_input) < 3:
           raise ValueError("Not enough commands.") 

        # Validate API
        if chosen_api not in ["starwars", "pokemon"]:
            raise ValueError("API not valid")

        # Get info from selected API

        if chosen_api == "starwars":
            subsearch = sys.argv[2]
            item = sys.argv[3].lower()
            details = search_in_swapi(
                subsearch,
                item
            )
        elif chosen_api == "pokemon":
            search_in_pokeapi(
                subsearch
            )
        
    except ValueError as e:
        print(e)

    else:
        if isinstance(details,dict):
            for key, value in details.items():
                print(f"{key}: {value}")
        elif isinstance(details,list):
            for name in details:
                print(name)

def get_info(url):    
    response = requests.get(url, timeout=10)
    if response.status_code == 200:
        data = response.json()
    return data

def select_item(subdata,item):
    for i in subdata:
        if item in i["name"].lower() or item == i["name"]:
            yield i

def filter_section(subsearch,item):
    match subsearch:
        case "character":
            get_character_details(item)
        case "planet":
            get_planet_details(item)
# STARWARS
# Character
def get_character_details(item):
    # Replace homeworld details
    homeworld = get_info(item["homeworld"])
    item["homeworld"] = homeworld["name"]

    # Replace films details
    films = [get_info(film)["title"] for film in item["films"]]
    item["films"] = " | ".join(films)
    
    # Replace vehicles details
    vehicles = [get_info(vehicle)["name"] for vehicle in item["vehicles"]]
    item["vehicles"]  = " | ".join(vehicles)
    
    # Replace starships details
    starships = [get_info(starship)["name"] for starship in item["starships"]]
    item["starships"] = " | ".join(starships)

    # Replace species details
    species = [get_info(specie)["name"] for specie in item["species"]]
    item["species"] = " | ".join(species)


# Planet
def get_planet_details(item):
    #Replace resident details
    residents = [get_info(resident)["name"] for resident in item["residents"]]
    item["residents"] = " | ".join(residents)

    # Replace films details
    films = [get_info(film)["title"] for film in item["films"]]
    item["films"] = " | ".join(films)

def search_in_swapi(subsearch, item):
    swapi_sections = {
        "character": "https://swapi.dev/api/people/", 
        "planet": "https://swapi.dev/api/planets/", 
        "film": "https://swapi.dev/api/films/", 
        "specie": "https://swapi.dev/api/species/", 
        "vehicle": "https://swapi.dev/api/vehicles/", 
        "starship": "https://swapi.dev/api/starships/"
    }
    if subsearch not in swapi_sections:
        raise ValueError("Section not available.")

    url = swapi_sections[subsearch]
    data = get_info(url)

    subdata = data["results"]

    if item == "all":
        all = [item["name"] for item in subdata]
        return all
    else:
        if item == "random":
            all = [item["name"] for item in subdata]
            item = random.choice(all)
        details = next(select_item(subdata,item),None)
        if not details:
            raise ValueError("Item not found.")
        else:
            filter_section(subsearch,details)
            return details
     

#2
def search_in_local():
    pass

#3
def search_randomly():
    pass


if __name__ == "__main__":
    main()