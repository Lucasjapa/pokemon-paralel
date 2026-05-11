import statistics
import threading

import pandas as pd
from multiprocessing import Process, Queue

import requests
import os
import time

from requests.adapters import HTTPAdapter
from urllib3 import Retry

BASE_URL = "https://pokeapi.co/api/v2/pokemon"
OUTPUT_DIR = "../option1-download/pokemon_images_seq"
RESULT_DIR = "../results"

# Session global
session = requests.Session()

retry = Retry(
    total=5,
    backoff_factor=1,
    status_forcelist=[429, 500, 502, 503, 504]
)

adapter = HTTPAdapter(max_retries=retry)

session.mount("http://", adapter)
session.mount("https://", adapter)

def download_pokemon(img_url, name):
    try:
        response = session.get(img_url, timeout=30)

        file_path = os.path.join(OUTPUT_DIR, f"{name}.png")

        with open(file_path, "wb") as f:
            f.write(response.content)

    except Exception as e:
        print(f"Erro ao baixar {name}: {e}")

if __name__ == "__main__":
    LIMIT = 1000  # pode testar com 100, 500, 1000
    EXECUCOES = 10
    tempos = []

    # Criando pasta para salvar as imagens
    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)

    # Coletando a lista de Pokémons
    response = requests.get(f"{BASE_URL}?limit={LIMIT}").json()
    pokemon_list = response["results"]

    for i in range(EXECUCOES):
        print(f"\n--- Iniciando Rodada {i + 1} ---")
        threads = []

        # Coletando a lista (se quiser medir apenas o download, deixe fora do loop)
        response = requests.get(f"{BASE_URL}?limit={LIMIT}").json()
        pokemon_list = response["results"]

        inicio = time.time()
        # Baixar as imagens dos Pokémons selecionados
        for pokemon in pokemon_list:
            try:
                pokemon_data = session.get(
                    pokemon["url"],
                    timeout=30
                ).json()

                name = pokemon_data["name"]

                img_url = pokemon_data["sprites"]["front_default"]

                t = threading.Thread(target=download_pokemon, args=(img_url, name))
                threads.append(t)
                t.start()

            except Exception as e:
                print(f"Erro em {pokemon['name']}: {e}")

        for t in threads:
            t.join()

        fim = time.time()
        tempo_rodada = fim - inicio
        tempos.append(tempo_rodada)
        print(f"Rodada {i + 1} concluída em: {tempo_rodada:.2f}s")

    # Cálculos finais
    media = statistics.mean(tempos)
    mediana = statistics.median(tempos)
    desvio_padrao = statistics.stdev(tempos)

    print("\n" + "=" * 40)
    print(f"RESULTADO FINAL ({LIMIT} Pokémons)")
    print("=" * 40)

    print(f"Tempo médio     : {media:.2f} s")
    print(f"Mediana         : {mediana:.2f} s")
    print(f"Desvio padrão   : {desvio_padrao:.2f} s")
    print(f"Melhor tempo    : {min(tempos):.2f} s")
    print(f"Pior tempo      : {max(tempos):.2f} s")

    print("=" * 40)

    # DataFrame
    df = pd.DataFrame({
        "Execução": range(1, len(tempos) + 1),
        "Tempo (s)": tempos
    })

    nome_arquivo = f"threads1_limit_{LIMIT}_execucoes_{EXECUCOES}.csv"

    RESULT_DIR_LIMIT = os.path.join(RESULT_DIR, f"limit_{LIMIT}")
    os.makedirs(RESULT_DIR_LIMIT, exist_ok=True)

    df.to_csv(os.path.join(RESULT_DIR_LIMIT, nome_arquivo), index=False)
