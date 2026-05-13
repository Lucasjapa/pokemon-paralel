import os
import time
from multiprocessing import Pool

from config import BASE_URL, OUTPUT_DIR, RESULT_DIR, session
from utils import download_pokemon
from utils import collect_pokemons
from stats import salvar_resultados

if __name__ == "__main__":
    LIMIT = 1000  # pode testar com 100, 500, 1000
    EXECUCOES = 10
    TP = 8

    tempos = []

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    response = session.get(f"{BASE_URL}?limit={LIMIT}", timeout=30).json()

    pokemon_list = response["results"]

    with Pool(processes=TP) as p:
        for i in range(EXECUCOES):
            print(f"\n--- Iniciando Rodada {i + 1} ---")

            inicio = time.time()

            data = collect_pokemons(session, pokemon_list)

            p.map(download_pokemon, data)

            fim = time.time()
            tempo_rodada = fim - inicio
            tempos.append(tempo_rodada)
            print(f"Rodada {i + 1} concluída em: {tempo_rodada:.2f}s")

    nome_arquivo = f"pool1_limit_{LIMIT}_execucoes_{EXECUCOES}_TP_{TP}.csv"
    salvar_resultados(tempos, LIMIT, RESULT_DIR, nome_arquivo)
