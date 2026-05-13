import os
import time
from concurrent.futures import ThreadPoolExecutor

from config import BASE_URL, OUTPUT_DIR, RESULT_DIR, session
from utils import download_pokemon
from utils import collect_pokemons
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
    response = session.get(f"{BASE_URL}?limit={LIMIT}").json()

    pokemon_list = response["results"]

    with ThreadPoolExecutor(max_workers=TP) as executor:
        for i in range(EXECUCOES):
            print(f"\n--- Iniciando Rodada {i + 1} ---")

            inicio = time.time()

            data = collect_pokemons(session, pokemon_list)

            executor.map(download_pokemon, data)

            fim = time.time()
            tempo_rodada = fim - inicio
            tempos.append(tempo_rodada)
            print(f"Rodada {i + 1} concluída em: {tempo_rodada:.2f}s")

    nome_arquivo = f"ConcurrentFutures1_limit_{LIMIT}_execucoes_{EXECUCOES}_TP_{TP}.csv"
    salvar_resultados(tempos, LIMIT, RESULT_DIR, nome_arquivo)
