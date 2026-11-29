# Dominância Fiscal e Resiliência Monetária: O Efeito Blanchard no Brasil e no Chile (2019–2025)

Repositório de replicação do *working paper* **"DOMINÂNCIA FISCAL E RESILIÊNCIA MONETÁRIA: o Efeito Blanchard no Brasil e no Chile (2019-2025)"**, de autoria de **Ezequias Silva Oliveira**.

📄 **Working Paper (PDF / DOI):** [Insira aqui o link do Zenodo após publicar]

---

## 📌 Resumo do Estudo
Este trabalho investiga a transmissão de choques de política monetária ao risco-país (EMBI+), ao câmbio e à inflação no Brasil e no Chile entre 2019 e 2025, contrastando duas economias que adotaram regimes de metas de inflação em 1999 sob arquiteturas fiscais distintas:
- **Brasil:** VAR(2) mensal com 5 variáveis (Dívida Bruta, IPCA, Selic, Câmbio e EMBI+) e dummy exógena para a COVID-19 (mar/2020–dez/2021). Um choque positivo na Selic eleva o EMBI+ de forma imediata e estatisticamente significativa (pico próximo de 9 bps, significativo até o 5º mês), corroborando o canal de risco do Efeito Blanchard (2004).
- **Chile:** VAR(1) mensal com 4 variáveis (IPC, TPM, Câmbio e EMBI+) e dummy exógena para a COVID-19. Sob a âncora da regra de balanço estrutural, o choque na TPM não contamina o risco soberano e o IPC responde na direção contracionista tradicional.

---

## 📂 Estrutura do Repositório
- `rodar_modelo_var.py`: Script completo em Python (`statsmodels`, `pandas`, `matplotlib`) contendo tratamento das séries mensais, testes de raiz unitária (ADF), teste de cointegração de Johansen, estimação dos modelos VAR, plotagem das Funções de Resposta a Impulso (IRFs) e diagnósticos de estabilidade e autocorrelação serial (Portmanteau / Ljung-Box).
- `Dominancia_Fiscal_Brasil_Chile_2019_2025_v1.pdf`: Texto completo do artigo (Versão 1.0).
- `irf_brasil_final.png` & `irf_chile_final.png`: Funções de Resposta a Impulso ortogonalizadas (horizonte de 10 meses).

---

## 📊 Fontes de Dados e Replicação
As séries temporais mensais (2019–2025) foram extraídas da base **Macrodados** e complementadas pelos relatórios da **Dirección de Presupuestos (DIPRES - Chile)**.

Para executar o código localmente:
```bash
pip install pandas numpy statsmodels matplotlib openpyxl
python rodar_modelo_var.py
