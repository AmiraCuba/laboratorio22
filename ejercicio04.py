import requests
respuesta = requests.get("https://pokeapi.co/api/v2/pokemon?limit=10")
respuestaJson = respuesta.json()
for pokemon in respuestaJson['results']:
    print(pokemon['name'])