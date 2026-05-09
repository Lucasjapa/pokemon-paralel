import statistics
import pandas as pd
from multiprocessing import Pool

import requests
import os
import time

BASE_URL = "https://pokeapi.co/api/v2/pokemon"
OUTPUT_DIR = "pokemon_images_seq"

def download_pokemon(img_url, name):
    img_data = requests.get(img_url).content
    file_path = os.path.join(OUTPUT_DIR, f"{name}.png")

    with open(file_path, "wb") as f:
        f.write(img_data)

if __name__ == "__main__":
    LIMIT = 100  # pode testar com 100, 500, 1000
    EXECUCOES = 10
    tempos = []

    # Criando pasta para salvar as imagens
    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)

    # Coletando a lista de Pokémons
    response = requests.get(f"{BASE_URL}?limit={LIMIT}").json()
    pokemon_list = response["results"]

    with Pool(processes=8) as p:
        for i in range(EXECUCOES):
            print(f"\n--- Iniciando Rodada {i + 1} ---")
            data = []

            # Coletando a lista (se quiser medir apenas o download, deixe fora do loop)
            response = requests.get(f"{BASE_URL}?limit={LIMIT}").json()
            pokemon_list = response["results"]

            inicio = time.time()
            # Baixar as imagens dos Pokémons selecionados
            for pokemon in pokemon_list:
                pokemon_data = requests.get(pokemon["url"]).json()
                name, img_url = pokemon_data["name"], pokemon_data["sprites"]["front_default"]

                data.append([img_url, name ])


            p.starmap(download_pokemon, data, chunksize=5)

            # print(f"Downloaded: {name}")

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

    nome_arquivo = f"pool_limit_{LIMIT}_execucoes_{EXECUCOES}.csv"

    df.to_csv(nome_arquivo, index=False)
