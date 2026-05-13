import os
from config import session, OUTPUT_DIR

def fetch_pokemon(session, pokemon):
    try:
        pokemon_data = session.get(
            pokemon["url"],
            timeout=30,
        ).json()

        name = pokemon_data["name"]
        img_url = pokemon_data["sprites"]["front_default"]

        return {"img_url": img_url, "name": name}

    except Exception as e:
        print(f"Erro em {pokemon['name']}: {e}")
        return None


def collect_pokemons(session, pokemon_list):
    data = []
    for pokemon in pokemon_list:
        job = fetch_pokemon(session, pokemon)
        if job is not None:
            data.append(job)
    return data


def download_pokemon(data):
    img_url = data["img_url"]
    name = data["name"]

    try:
        response = session.get(img_url, timeout=30)

        file_path = os.path.join(OUTPUT_DIR, f"{name}.png")

        with open(file_path, "wb") as f:
            f.write(response.content)

    except Exception as e:
        print(f"Erro ao baixar {name}: {e}")