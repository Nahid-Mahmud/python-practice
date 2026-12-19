import requests

baseUrl = "https://pokeapi.co/api/v2/pokemon"


def get_pokemon_info(number: int):
    url = f"{baseUrl}/{number}"
    response = requests.get(url)
    print(response.json())


pokemon_number = 86

get_pokemon_info(pokemon_number)
