import requests
import os
import time

BASE_URL = "https://pokeapi.co/api/v2/pokemon"
OUTPUT_DIR = "pokemon_images_seq"

if __name__ == "__main__":
    LIMIT = 100  # pode testar com 100, 500, 1000
    EXECUCOES = 10
    tempos = []

    # Criando pasta para salvar as imagens
    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)

    # Coletando a lista de Pokémons
    response = requests.get(f"{BASE_URL}?limit={LIMIT}").json()
    pokemonList = response["results"]

    for i in range(EXECUCOES):
        print(f"\n--- Iniciando Rodada {i + 1} ---")

        # Limpeza da pasta
        for arquivo in os.listdir(OUTPUT_DIR):
            os.remove(os.path.join(OUTPUT_DIR, arquivo))

        # Coletando a lista (se quiser medir apenas o download, deixe fora do loop)
        response = requests.get(f"{BASE_URL}?limit={LIMIT}").json()
        pokemonList = response["results"]

        inicio = time.time()
        # Baixar as imagens dos Pokémons selecionados
        for pokemon in pokemonList:
            pokemonData = requests.get(f"{pokemon["url"]}").json()
            name, imgUrl = pokemonData["name"], pokemonData["sprites"]["front_default"]
            imgData = requests.get(imgUrl).content
            filePath = os.path.join(OUTPUT_DIR, f"{name}.png")

            with open(filePath, "wb") as f:
                f.write(imgData)

            # print(f"Downloaded: {name}")

        fim = time.time()
        tempo_rodada = fim - inicio
        tempos.append(tempo_rodada)
        print(f"Rodada {i + 1} concluída em: {tempo_rodada:.2f}s")


    # Cálculos finais
    media = sum(tempos) / EXECUCOES
    print(f"\n" + "="*30)
    print(f"RESULTADO FINAL ({LIMIT} Pokémons)")
    print(f"Tempo Médio: {media:.2f} segundos")
    print(f"Melhor Tempo: {min(tempos):.2f} segundos")
    print(f"Pior Tempo: {max(tempos):.2f} segundos")
    print("="*30)
