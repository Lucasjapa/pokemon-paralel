import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="whitegrid")

# =========================================================
# DADOS
# =========================================================

cargas = [100, 500, 1000]

tempo_sequencial = [4.635, 22.318, 107.859]
tempo_multiprocessing = [2.477, 16.371, 33.856]
tempo_threading = [2.779, 10.434, 18.835]

tempo_pool_2 = [3.155, 16.021, 32.483]
tempo_pool_4 = [2.880, 12.925, 26.592]
tempo_pool_8 = [2.493, 12.074, 23.875]

tempo_cf_2 = [1.943, 9.444, 18.103]
tempo_cf_4 = [1.933, 9.744, 18.327]
tempo_cf_8 = [1.932, 9.681, 18.405]

# =========================================================
# GRÁFICO 1 — VISÃO GERAL
# =========================================================

plt.figure(figsize=(10, 6))

plt.plot(cargas, tempo_sequencial,
         marker='o', linewidth=2.5, label='Sequencial')

plt.plot(cargas, tempo_multiprocessing,
         marker='s', linewidth=2.2, label='MP')

plt.plot(cargas, tempo_threading,
         marker='d', linewidth=2.2, label='Thread')

plt.plot(cargas, tempo_pool_2,
         marker='^', linestyle='--', label='Pool-2')

plt.plot(cargas, tempo_pool_4,
         marker='^', linestyle='-.', label='Pool-4')

plt.plot(cargas, tempo_pool_8,
         marker='^', label='Pool-8')

plt.plot(cargas, tempo_cf_2,
         marker='X', linewidth=2.5, label='CF-2')

plt.plot(cargas, tempo_cf_4,
         marker='X', linestyle='--', label='CF-4')

plt.plot(cargas, tempo_cf_8,
         marker='X', linestyle=':', label='CF-8')

plt.title('Escalabilidade Geral das Abordagens')

plt.xlabel('Carga de Trabalho')

plt.ylabel('Mediana do Tempo de Execução (s)')

plt.xticks(cargas)

plt.grid(True, linestyle='--', alpha=0.6)

plt.legend(fontsize=8)

plt.tight_layout()

plt.savefig(
    'escalabilidade_geral.png',
    dpi=300,
    bbox_inches='tight'
)

plt.close()

# =========================================================
# GRÁFICO 2 — ZOOM NAS MELHORES ABORDAGENS
# =========================================================

plt.figure(figsize=(10, 6))

plt.plot(cargas, tempo_threading,
         marker='d', linewidth=2.5, label='Thread')

plt.plot(cargas, tempo_pool_8,
         marker='^', linewidth=2.2, label='Pool-8')

plt.plot(cargas, tempo_cf_2,
         marker='X', linewidth=2.5, label='CF-2')

plt.plot(cargas, tempo_cf_4,
         marker='X', linestyle='--', linewidth=2.2, label='CF-4')

plt.plot(cargas, tempo_cf_8,
         marker='X', linestyle=':', linewidth=2.2, label='CF-8')

plt.title('Zoom das Abordagens Mais Eficientes')

plt.xlabel('Carga de Trabalho')

plt.ylabel('Mediana do Tempo de Execução (s)')

plt.xticks(cargas)

plt.ylim(0, 30)

plt.grid(True, linestyle='--', alpha=0.6)

plt.legend(fontsize=9)

plt.tight_layout()

plt.savefig(
    'escalabilidade_zoom.png',
    dpi=300,
    bbox_inches='tight'
)

plt.close()

print("Imagens geradas com sucesso!")
print(" - escalabilidade_geral.png")
print(" - escalabilidade_zoom.png")