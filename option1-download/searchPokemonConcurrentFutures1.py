import os
import time
from concurrent.futures import ThreadPoolExecutor

import requests

from config import BASE_URL, OUTPUT_DIR, RESULT_DIR, session
from downloader import download_pokemon
from stats import salvar_resultados

if __name__ == "__main__":
    LIMIT = 1000  # pode testar com 100, 500, 1000
    EXECUCOES = 10
    TP = 8
    tempos = []

    # Criando pasta para salvar as imagens
    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)

    # Coletando a lista de Pokémons
    response = requests.get(f"{BASE_URL}?limit={LIMIT}").json()
    pokemon_list = response["results"]

    with ThreadPoolExecutor(max_workers=TP) as executor:
        for i in range(EXECUCOES):
            print(f"\n--- Iniciando Rodada {i + 1} ---")
            data = []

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

                    data.append({"img_url": img_url, "name": name})

                except Exception as e:
                    print(f"Erro em {pokemon['name']}: {e}")

            executor.map(download_pokemon, data)

            fim = time.time()
            tempo_rodada = fim - inicio
            tempos.append(tempo_rodada)
            print(f"Rodada {i + 1} concluída em: {tempo_rodada:.2f}s")

    nome_arquivo = f"ConcurrentFutures1_limit_{LIMIT}_execucoes_{EXECUCOES}_TP_{TP}.csv"
    salvar_resultados(tempos, LIMIT, RESULT_DIR, nome_arquivo)
