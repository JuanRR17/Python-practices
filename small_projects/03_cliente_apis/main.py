import sys
import json
import random
from pathlib import Path

import requests

data_folder = Path("data")

def main(user_input):

    try:
        # Check user input
        #user_input = sys.argv
        if len(user_input) == 1:
            print(guide())
            sys.exit()
        chosen_api = user_input[1]

        # Validate API
        if chosen_api not in ["starwars", "pokemon", "load"]:
            print("API not valid")
            print(guide())
            sys.exit()

        #Get info from saved files
        #python main.py load <pokemon|starwars> <name|id>
        if user_input[1] == "load":
            if len(user_input) < 4:
                print("Not enough commands.")
                print(guide())
                sys.exit()
            elif user_input[2] not in ["pokemon","starwars"]:
                print(user_input[2])
                print("API not valid")
                print(guide())
                sys.exit()
            else:
                details = load_search(user_input[2],user_input[3])

        # Get info from selected API

        if chosen_api == "starwars":
            if len(user_input) < 4:
                print("Not enough commands.")
                print(guide())
                sys.exit()
            subsearch = user_input[2]
            item = user_input[3].lower()
            if len(user_input) in [4,5]:
                details = search_in_swapi(
                    subsearch,
                    item
                )
                if len(user_input) == 5 and user_input[4] == "--save":
                    if details:
                        save_search(chosen_api,details["name"],details)

        elif chosen_api == "pokemon":
            if len(user_input) < 3:
                print("Not enough commands.")
                print(guide())
                sys.exit()    
            subsearch = user_input[2]
            if len(user_input) == 3 and subsearch != "--save":
                details = search_in_pokeapi(user_input)

            elif len(user_input) == 4 and user_input[3] == "--save":
                details = search_in_pokeapi(user_input)
                if details:
                    save_search(chosen_api,details["name"],details)
            elif len(user_input) == 5 and subsearch == "compare":
                details = search_in_pokeapi(user_input)
            else:
                print(guide())
                sys.exit()

    except ValueError as e:
        print(e)

    else:
        if isinstance(details,dict):
            for key, value in details.items():
                if isinstance(value,list):
                    value = " | ".join(value)
                print(f"{key.title()}: {value}")
        elif isinstance(details,list):
            if user_input[2] == "all" or user_input[3] == "all":
                if chosen_api == "pokemon":
                    print(" | ".join([detail["name"] for detail in details ]))
                if chosen_api == "starwars":
                    print(" | ".join(details))
            elif len(details) == 8:
                print("\n".join(details))
            elif len(details) == 7:
                print(" | ".join(details))

def load_search(chosen_api,name):
    file_name = f"{data_folder}/{chosen_api}/{name}.json"
    try:
        with open(file_name,"r", encoding="utf-8") as json_file:
            return json.load(json_file)
    except FileNotFoundError:
        print(f"{name}.json not found on local.")

def save_search(chosen_api,name,details):
    file_name = f"{data_folder}/{chosen_api}/{name}.json"

    with open(file_name, "w", encoding="utf-8") as file:
        json.dump(
            details,
            file,
            indent=4,
            ensure_ascii=False
        )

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

# STARWARS
#Get details
def get_details(item):
    fields_to_expand = [
        "homeworld",
        "films",
        "vehicles",
        "starships",
        "species",
        "residents"
        ]
    
    for field in fields_to_expand:
        if field in item:
            if field == "homeworld":
                homeworld = get_info(item["homeworld"])
                item["homeworld"] = homeworld["name"]
            elif field == "films":
                items = [get_info(url)["title"] for url in item[field]]
                item[field] = " | ".join(items)
            else:
                items = [get_info(url)["name"] for url in item[field]]
                item[field] = " | ".join(items)

    return item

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
    if subsearch != "film":
        all_names = [item["name"] for item in data["results"]]
    else:
        all_names = [item["title"] for item in data["results"]]
    try:
        next_page = get_info(data["next"])
        while next_page["next"]:
            if subsearch != "film":
                page =  [item["name"] for item in next_page["results"]]
            else:
                page =  [item["title"] for item in next_page["results"]]
            all_names += page
            next_page = get_info(next_page["next"])
    except:
        pass

    if item == "all":
        return sorted(all_names)
    elif item == "random":
            item = random.choice(all_names)
    
    details = {}
    for element in all_names:
        if item.lower() in element.lower() or item == element.lower():
            details = next(select_item(data,item),None)
            break
    if not details:
        raise ValueError("Item not found.")
    
    details = get_details(details)
    return details

# pokeAPI
def repr_pokemon(details):
    return {
        "name":details["name"].title(),
        "id":details["id"],
        "height":details["height"],
        "weight":details["weight"],
        "types":details["types"],
        "abilities":details["abilities"],
        "stats":details["stats"],
    }


def select_pokemon(name, url_pokemon = ""):
    url = "https://pokeapi.co/api/v2/pokemon/"
    data = get_info(url)
    if url_pokemon:
        details = get_info(url_pokemon)
        details = get_details_pokemon(details)
        pokemon = repr_pokemon(details)
        yield pokemon
    else:
        count = 0
        while True:
            for i in data["results"]:
                if isinstance(name,str):
                    if name in i["name"].lower() or name == i["name"]:
                        details = get_info(i["url"])
                        details = get_details_pokemon(details)
                        pokemon = repr_pokemon(details)
                        yield pokemon
                elif isinstance(name,int):
                    poke_id = int(i["url"].split("/")[-2])
                    if name == poke_id:
                        details = get_info(i["url"])
                        details = get_details_pokemon(details)
                        pokemon = repr_pokemon(details)
                        yield pokemon
                
            if data["next"] == None:
                raise ValueError(f"Pokemon '{name}' not found.")
            data = get_info(data["next"])
            count += 1
            print(f"Searching: {count*100/67:.1f} %")

def get_details_pokemon(pokemon):
    fields_to_expand = [
        "abilities",
        "types",
        "stats",
        ]
    for field in fields_to_expand:
        if field in pokemon:
            if field == "abilities":
                single = "ability"
            else:
                single = field[:-1]
            pokemon[field] = [f[single]["name"] for f in pokemon[field]]
    
    return pokemon

def search_in_pokeapi(args:list) -> list:
    item:str = user_input[2]
    pokemon = {}
    if len(args) == 5:
        if item == "compare":
            pokemon1_name:str = user_input[3].lower()
            try:
                id1 = int(pokemon1_name)
            except ValueError:
                id1 = pokemon1_name.lower()

            pokemon2_name:str = user_input[4].lower()
            try:
                id2 = int(pokemon2_name)
            except ValueError:
                id2 = pokemon2_name.lower()

            pokemon1 = next(select_pokemon(id1),None)
            pokemon2 = next(select_pokemon(id2),None)

            comparison_text = [ 
                "=== POKEMONS COMPARISON ===",
                f"Name: {pokemon1["name"]} | {pokemon2["name"]}",
                f"Id: {pokemon1["id"]} | {pokemon2["id"]}",
                f"Height: {pokemon1["height"]} | {pokemon2["height"]}",
                f"Weight: {pokemon1["weight"]} | {pokemon2["weight"]}",
                f"Abilities: {", ".join(pokemon1["abilities"])} | {",".join(pokemon2["abilities"])}",
                f"Types: {", ".join(pokemon1["types"])} | {", ".join(pokemon2["types"])}",
                f"Stats: {", ".join(pokemon1["stats"])} | {", ".join(pokemon2["stats"])}",
                ]
        return comparison_text

    if len(args) in [3,4]:            
        # Random
        if len(args) == 3 and item in ["random", "all"]:
            # Get all names from the API
            url = "https://pokeapi.co/api/v2/pokemon/"
            data = get_info(url)
            all_names = [item for item in data["results"]]
            next_page = get_info(data["next"])
            count = 1
            while next_page["next"]:
                page = [item for item in next_page["results"]]
                all_names += page
                next_page = get_info(next_page["next"])
                count += 1
                print(f"Progress: {count*100/67:.1f} %")
            if item == "random":
                random_pokemon = random.choice(all_names)
                pokemon = next(select_pokemon(random_pokemon["name"],random_pokemon["url"]),None)
            elif item == "all":
                return all_names
        elif len(args) == 3 or (len(args) == 4 and user_input[3] == "--save"):
            try:
                id = int(item)
            except ValueError:
                id = item.lower()
            pokemon = next(select_pokemon(id),None)
        
        if not pokemon:
            raise ValueError("Pokemon not found.")
        else:
            return pokemon

# Guide
def guide():
    text = [
        "API EXPLORER\n",
        "\n",
        "Usage:\n",
        "python main.py pokemon <name|id|random|all>\n",
        "python main.py pokemon <name|id|random|all> --save\n",
        "python main.py pokemon compare <name1|id1> <name2|id2>\n",
        "\n",
        "python main.py starwars <character|planet|film|starship> <name|random|all>\n",
        "\n",
        "Examples:\n",
        "python main.py starwars character luke\n",
        "python main.py pokemon pikachu\n",
    ]
    return " ".join(text)

if __name__ == "__main__":
    user_input = sys.argv
    main(user_input)