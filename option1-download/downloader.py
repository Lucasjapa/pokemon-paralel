import os
from config import session, OUTPUT_DIR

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