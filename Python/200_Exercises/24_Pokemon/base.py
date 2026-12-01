import requests

pokemon = requests.get("https://pokeapi.co/api/v2/pokemon/pikachu").json()

# Use this JSON formatter to better visualize the JSON from the Pokemon website
# https://jsonformatter.org/json-viewer
x = input("What pokemon do you want to learn about: ")
poke = requests.get("https://pokeapi.co/api/v2/pokemon/"+x).json()
print("Name: "+str(poke["name"]))
print("Height: "+str(poke["height"]))
print("Weight: "+str(poke["weight"]))
print("Base Experience: "+str(poke["base_experience"]))
print("Ability: ", poke["abilities"][0]["ability"]["name"])
print("Ability: ", poke["abilities"][1]["ability"]["name"])