import pandas as pd
import numpy as np
import statsmodels.api as sm
from statsmodels.tsa.vector_ar.var_model import VAR
import matplotlib.pyplot as plt
import warnings

# Silenciando os avisos de estilo do Excel
warnings.filterwarnings('ignore', category=UserWarning, module='openpyxl')

print("=== 1. CARREGANDO E LIMPANDO OS DADOS (2019-2025) ===")

def carregar_serie(arquivo, nome_coluna_valor):
    df = pd.read_excel(arquivo)
    df = df.iloc[:, [0, 1]]
    df.columns = ['Data', nome_coluna_valor]
    df['Data'] = pd.to_datetime(df['Data'], format='mixed', dayfirst=True, errors='coerce')
    df = df.dropna(subset=['Data'])
    df[nome_coluna_valor] = pd.to_numeric(df[nome_coluna_valor], errors='coerce')
    df = df.set_index('Data')
    df = df.resample('ME').mean()
    return df

# --- BRASIL (5 Variáveis: Inclui Dívida Bruta mensal do BCB) ---
br_divida = carregar_serie('Dívida Bruta PIB_BRASIL_2019_2025.XLSX', 'BR_Divida')
br_ipca   = carregar_serie('IPCA_BRASIL_2019_2025.XLSX', 'BR_IPCA')
br_juros  = carregar_serie('Taxa de Juros_BRASIL_2019_2025.XLSX', 'BR_Juros')
br_cambio = carregar_serie('Câmbio BRL.USD_BRASIL_2019_2025.XLSX', 'BR_Cambio')
br_embi   = carregar_serie('EMBI_BRASIL_2019_2025.XLSX', 'BR_Embi')

# ORDENAÇÃO DE CHOLESKY CORRIGIDA: Lentas (Dívida, Inflação) -> Juros -> Rápidas (Câmbio, Risco)
df_brasil = pd.concat([br_divida, br_ipca, br_juros, br_cambio, br_embi], axis=1).dropna()
print(f"✅ Base do Brasil unificada! Amostra: {df_brasil.shape}")

# --- CHILE (4 Variáveis: Exclui Dívida devido à periodicidade anual/trimestral da DIPRES) ---
cl_ipc    = carregar_serie('IPC_CHILE_2019_2025.XLSX', 'CL_IPC')
cl_juros  = carregar_serie('Taxa de Juros_CHILE_2019_2025.XLSX', 'CL_Juros')
cl_cambio = carregar_serie('Câmbio CLP.USD_CHILE_2019_2025.XLSX', 'CL_Cambio')
cl_embi   = carregar_serie('EMBI_CHILE_2019_2025.XLSX', 'CL_Embi')

# ORDENAÇÃO DE CHOLESKY CORRIGIDA
df_chile = pd.concat([cl_ipc, cl_juros, cl_cambio, cl_embi], axis=1).dropna()
print(f"✅ Base do Chile unificada! Amostra: {df_chile.shape}")

# --- CRIANDO A DUMMY DA PANDEMIA (Mar/2020 a Dez/2021) ---
exog_br = pd.DataFrame(0, index=df_brasil.index, columns=['Dummy_Covid'])
exog_br.loc['2020-03-01':'2021-12-31', 'Dummy_Covid'] = 1

exog_cl = pd.DataFrame(0, index=df_chile.index, columns=['Dummy_Covid'])
exog_cl.loc['2020-03-01':'2021-12-31', 'Dummy_Covid'] = 1

print("\n=== 2. ESTIMANDO O MODELO VAR PARA O BRASIL (COM DUMMY E LAG=2 / BIC) ===")
model_br = VAR(df_brasil, exog=exog_br)
results_br = model_br.fit(maxlags=2, ic='bic')
print(f"Lag final utilizado (Brasil): {results_br.k_ar}")

irf_br = results_br.irf(10)
fig_br = irf_br.plot(orth=True)
plt.suptitle("IRF - Brasil (Cholesky Corrigida + Dummy Covid + Lag 2)", fontsize=14)
plt.savefig("irf_brasil_final.png", dpi=300, bbox_inches='tight')
print("✅ Gráfico do Brasil salvo como 'irf_brasil_final.png'!")
plt.close()

print("\n=== 3. ESTIMANDO O MODELO VAR PARA O CHILE (COM DUMMY E LAG=2 / BIC) ===")
model_cl = VAR(df_chile, exog=exog_cl)
results_cl = model_cl.fit(maxlags=2, ic='bic')
print(f"Lag final utilizado (Chile): {results_cl.k_ar}")

irf_cl = results_cl.irf(10)
fig_cl = irf_cl.plot(orth=True)
plt.suptitle("IRF - Chile (Cholesky Corrigida + Dummy Covid + Lag 2)", fontsize=14)
plt.savefig("irf_chile_final.png", dpi=300, bbox_inches='tight')
print("✅ Gráfico do Chile salvo como 'irf_chile_final.png'!")