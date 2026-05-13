import os
import time
from multiprocessing import Process

from config import BASE_URL, OUTPUT_DIR, RESULT_DIR, session
from utils import download_pokemon
from utils import fetch_pokemon
from stats import salvar_resultados

if __name__ == "__main__":
    LIMIT = 1000  # pode testar com 100, 500, 1000
    EXECUCOES = 10
    tempos = []

    # Criando pasta para salvar as imagens
    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)

    # Coletando a lista de Pokémons
    response = session.get(f"{BASE_URL}?limit={LIMIT}", timeout=30).json()
    pokemon_list = response["results"]

    for i in range(EXECUCOES):
        print(f"\n--- Iniciando Rodada {i + 1} ---")
        processes = []

        inicio = time.time()
        for pokemon in pokemon_list:
            job = fetch_pokemon(session, pokemon)
            p = Process(target=download_pokemon, args=(job,))
            processes.append(p)
            p.start()

        for p in processes:
            p.join()

        fim = time.time()
        tempo_rodada = fim - inicio
        tempos.append(tempo_rodada)
        print(f"Rodada {i + 1} concluída em: {tempo_rodada:.2f}s")

    nome_arquivo = f"multiprocessing1_limit_{LIMIT}_execucoes_{EXECUCOES}.csv"
    salvar_resultados(tempos, LIMIT, RESULT_DIR, nome_arquivo)
