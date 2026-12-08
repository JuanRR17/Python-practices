import sys
import json
import random

import requests

def main():

    try:
        # Check user input
        user_input = sys.argv
        if len(user_input) == 1:
            print(guide())
            sys.exit()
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
            print(" |  ".join(details))

def get_info(url):    
    response = requests.get(url, timeout=10)
    if response.status_code == 200:
        data = response.json()
    return data

def select_item(data,item):
    subdata = data["results"]
    while True:
        for i in subdata:
            if item in i["name"].lower() or item == i["name"]:
                yield i
        subdata = get_info(data["next"])["results"] 
        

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

    # subdata = data["results"]

    all_names = [item["name"] for item in data["results"]]
    next_page = get_info(data["next"])
    while next_page["next"]:
        page =  [item["name"] for item in next_page["results"]]
        all_names += page
        next_page = get_info(next_page["next"])

    #print(sorted(all_names))

    if item == "all":
        return sorted(all_names)
    elif item == "random":
            item = random.choice(all_names)
    else:
        for element in all_names:
            if item in element.lower() or item == element.lower():
                print(element)
                details = next(select_item(data,item),None)
                break
        if not details:
            raise ValueError("Item not found.")
        
        filter_section(subsearch,details)
        return details
     

# Guide
def guide():
    text = [
        "API EXPLORER\n",
        "\n",
        "Usage:\n",
        "python main.py pokemon <name|id|random>\n",
        "python main.py pokemon compare <pokemon1> <pokemon2>\n",
        "\n",
        "python main.py starwars <character|planet> <name|random>\n",
        "python main.py starwars <character|planet|film|starship> all\n",
        "python main.py starwars film <id>\n",
        "python main.py starwars starship <id>\n",
        "\n",
        "Example:\n",
        "python main.py pokemon pikachu\n",
    ]
    return " ".join(text)

#3
def search_randomly():
    pass


if __name__ == "__main__":
    main()