# app.py
import streamlit as st
import pandas as pd
import numpy as np
import joblib
import os
import plotly.express as px
import plotly.graph_objects as go

# Configuração básica
st.set_page_config(page_title="TrackVision — Previsor de Fretes", layout="wide")
st.title("🚛 TrackVision")

# ---------- Sidebar (menu) ----------
st.sidebar.title("🚛 TrackVision")
page = st.sidebar.radio("Navegação", ["Dashboard", "Sobre o projeto"], index=0)

# CSS simples p/ KPIs
st.markdown("""
<style>
.kpi-card {background: rgba(255,255,255,0.04); border: 1px solid rgba(255,255,255,0.08);
           border-radius: 16px; padding: 16px;}
.kpi-title { font-size: 0.85rem; color: #a3a3a3; margin-bottom: 4px; }
.kpi-value { font-size: 1.6rem; font-weight: 700; }
.small { color:#a3a3a3; font-size: 0.9rem; }
</style>
""", unsafe_allow_html=True)

# Página: Sobre o projeto
if page == "Sobre o projeto":
    st.header("ℹ️ Sobre o TrackVision")
    st.markdown("""
**TrackVision** é um painel simples e objetivo para **prever o custo de fretes (R$/ton)** a partir de dados históricos já limpos. Com base em um modelo de **Machine Learning (XGBoost)** treinado previamente, o app faz a inferência linha a linha e consolida os resultados por **mês/ano**, oferecendo **KPIs**, **tabelas-resumo** e **gráficos** fáceis de interpretar. O foco é dar suporte rápido à tomada de decisão, permitindo comparar meses, analisar centros e exportar resultados, sem exigir conhecimento técnico avançado ou múltiplos passos de preparação dentro do próprio app.

### Objetivo
Estimar o custo por tonelada **por mês** a partir de registros transacionais já limpos, permitindo análises
rápidas por período e por centro.

### Como usar
1) **Faça upload** de um arquivo **CSV ou XLSX**.  
2) O app **limpa** levemente a base (features numéricas simples) e **carrega o modelo**.  
3) O resultado aparece em **abas**: visão geral, resumo mensal, centros, distribuição, importância e destaques por mês.  
4) Você pode **baixar** o CSV completo com predições ou o **resumo mensal**.

### ⚠️ Limitações
- Não é um modelo de séries temporais “gerador de datas”. Ele **prevê sobre as linhas existentes** e resume por mês.
- Se o dataset não tiver meses “futuros” (em relação ao horizonte escolhido), as tabelas/plots do horizonte podem ficar vazios.
- Caso seus meses estejam em **português** (ex.: `Mar/2024`) e o parse falhe, use o mapeamento PT-BR (já temos versão alternativa).

### 🔧 Dicas
- Garanta que **valores numéricos** estejam numéricos (o app faz `coerce`, mas limpezas prévias ajudam).
- Se quiser filtrar por **Centro/Unidade**, posso adicionar filtros globais facilmente.

__Versão UI__: 1.0 • **Modelo**: XGBoost (bundle joblib)
""")
    st.stop()

# Função de limpeza (simples, baseada no notebook)
def limpar_base(df):
    df = df.copy()
    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

    if "distancia" not in df.columns:
        df["distancia"] = 100.0

    if "valor_cte" in df.columns:
        df["valor_cte"] = pd.to_numeric(df["valor_cte"], errors="coerce").fillna(0)
        df["valor_cte_log"] = np.log1p(df["valor_cte"])
    else:
        df["valor_cte"] = 0
        df["valor_cte_log"] = 0

    if "total_imposto" in df.columns:
        df["total_imposto"] = pd.to_numeric(df["total_imposto"], errors="coerce").fillna(0)
        df["total_imposto_log"] = np.log1p(df["total_imposto"])
    else:
        df["total_imposto"] = 0
        df["total_imposto_log"] = 0

    df["distancia_log"] = np.log1p(df["distancia"])

    if "volume_graneis_solidos" in df.columns:
        df["volume_graneis_solidos_ton"] = pd.to_numeric(df["volume_graneis_solidos"], errors="coerce").fillna(0)
        df.loc[df["volume_graneis_solidos_ton"] > 1000, "volume_graneis_solidos_ton"] /= 1000
    else:
        df["volume_graneis_solidos_ton"] = 0

    def preco(row):
        if row["distancia"] > 0 and row["volume_graneis_solidos_ton"] > 0 and row["valor_cte"] > 0:
            return (row["valor_cte"] / row["distancia"]) / row["volume_graneis_solidos_ton"]
        return 0
    df["preco_km_ton"] = df.apply(preco, axis=1)

    return df.fillna(0)

# Carregamento do modelo
modelo_path = "./notebooks/modelo_frete_xgb.joblib"
if not os.path.exists(modelo_path):
    st.warning("⚠️ Coloque o arquivo `modelo_frete_xgb.joblib` na pasta ./notebooks/")
    st.stop()

bundle = joblib.load(modelo_path)
model = bundle["model"]
feature_order = bundle["feature_order"]

# Upload do CSV e Predição
st.subheader("📤 Upload da base para previsão")
uploaded = st.file_uploader("Selecione um arquivo CSV ou XLSX (com 'Mês' ou 'Data da Emissão')", type=["csv", "xlsx"])

if uploaded is not None:
    # Leitura
    if uploaded.name.endswith(".xlsx"):
        df_raw = pd.read_excel(uploaded)
    else:
        df_raw = pd.read_csv(uploaded, sep=None, engine="python")

    st.write("📋 Prévia dos dados:")
    st.dataframe(df_raw.head())

    # Criação da coluna ms (chave temporal)
    if "ms" not in df_raw.columns:
        if "Mês" in df_raw.columns:
            df_raw["ms"] = df_raw["Mês"].astype(str)
        elif "Data da Emissão" in df_raw.columns:
            anos = pd.to_datetime(df_raw["Data da Emissão"], errors="coerce").dt.year
            meses = pd.to_datetime(df_raw["Data da Emissão"], errors="coerce").dt.month
            df_raw["ms"] = pd.to_datetime(
                dict(year=anos.fillna(2000).astype(int), month=meses.fillna(1).astype(int), day=1)
            ).dt.strftime("%b/%Y")
        else:
            st.error("❌ É necessário ter a coluna 'ms', 'Mês' ou 'Data da Emissão' no arquivo.")
            st.stop()

    # Limpeza
    df_clean = limpar_base(df_raw)

    # Garante que todas as colunas do modelo existam
    for col in feature_order:
        if col not in df_clean.columns:
            df_clean[col] = 0

    # Seleciona colunas e converte para numérico
    X = df_clean[feature_order]
    X = X.apply(pd.to_numeric, errors="coerce").fillna(0)

    # Predição (log → real)
    y_pred_log = model.predict(X)
    y_pred = np.expm1(y_pred_log)

    # Junta com dados originais
    df_result = df_raw.copy()
    df_result["pred_r$/ton"] = y_pred
    df_result["ms"] = df_result["ms"].astype(str)

    # Conversão ms → datetime real
    df_result["ms_dt"] = pd.to_datetime(df_result["ms"], format="%b/%Y", errors="coerce")
    df_result = df_result.dropna(subset=["ms_dt"]).sort_values("ms_dt")

    # Seleção do horizonte de previsão
    st.subheader("📅 Horizonte de previsão")
    horizonte = st.radio("Selecione o horizonte de previsão", ["Próximos 6 meses", "Próximos 12 meses"], horizontal=True)
    n_meses = 6 if horizonte == "Próximos 6 meses" else 12

    meses_unicos = df_result["ms_dt"].drop_duplicates().sort_values()
    meses_futuros_dt = meses_unicos.tail(n_meses)
    df_futuro = df_result[df_result["ms_dt"].isin(meses_futuros_dt)].copy()

    # Resumos por mês
    resumo_futuro = (
        df_futuro.groupby(["ms", "ms_dt"])["pred_r$/ton"]
        .agg(media="mean",
             p25=lambda s: np.percentile(s, 25),
             p75=lambda s: np.percentile(s, 75),
             minimo="min", maximo="max", registros="count")
        .reset_index()
        .sort_values("ms_dt")
    )

    serie_mensal = (
        df_result.groupby(["ms", "ms_dt"])["pred_r$/ton"]
        .mean().reset_index().sort_values("ms_dt")
    )

    # KPIs do horizonte
    st.subheader("🔎 Destaques do Horizonte Selecionado")
    col1, col2, col3, col4 = st.columns(4)
    if not resumo_futuro.empty:
        media_hor = resumo_futuro["media"].mean()
        min_hor = resumo_futuro["minimo"].min()
        max_hor = resumo_futuro["maximo"].max()
        total_reg = int(resumo_futuro["registros"].sum())

        delta_txt = "—"
        if len(resumo_futuro) >= 2:
            last = resumo_futuro.iloc[-1]["media"]
            prev = resumo_futuro.iloc[-2]["media"]
            if prev != 0:
                delta = (last - prev) / prev * 100
                delta_txt = f"{'▲' if delta>=0 else '▼'} {abs(delta):.1f}% m/m"

        with col1:
            st.markdown(f'<div class="kpi-card"><div class="kpi-title">Média prevista</div>'
                        f'<div class="kpi-value">R$ {media_hor:,.2f}</div></div>', unsafe_allow_html=True)
        with col2:
            st.markdown(f'<div class="kpi-card"><div class="kpi-title">Faixa (mín–máx)</div>'
                        f'<div class="kpi-value">R$ {min_hor:,.2f} – R$ {max_hor:,.2f}</div></div>', unsafe_allow_html=True)
        with col3:
            st.markdown(f'<div class="kpi-card"><div class="kpi-title">Registros usados</div>'
                        f'<div class="kpi-value">{total_reg:,}</div></div>', unsafe_allow_html=True)
        with col4:
            st.markdown(f'<div class="kpi-card"><div class="kpi-title">Variação mensal</div>'
                        f'<div class="kpi-value">{delta_txt}</div></div>', unsafe_allow_html=True)
    else:
        st.info("Não há dados no horizonte selecionado.")

    # Abas
    tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
        "📌 Visão Geral", "📋 Tabela Mensal", "🏭 Centros", "📊 Distribuição", "🧠 Importância", "📅 Destaques por Mês"
    ])

    # ---- TAB 1: Visão Geral
    with tab1:
        st.markdown("#### Histórico vs Previsão (Média Mensal)")
        df_historico = serie_mensal[~serie_mensal["ms_dt"].isin(meses_futuros_dt)]
        df_prev = serie_mensal[serie_mensal["ms_dt"].isin(meses_futuros_dt)]

        fig = go.Figure()
        fig.add_trace(go.Scatter(x=df_historico["ms_dt"], y=df_historico["pred_r$/ton"],
                                 mode="lines+markers", name="Histórico", line=dict(color="lightblue")))
        if not df_prev.empty:
            fig.add_trace(go.Scatter(x=df_prev["ms_dt"], y=df_prev["pred_r$/ton"],
                                     mode="lines+markers", name="Previsão (média)",
                                     line=dict(color="orange", dash="dash")))
        fig.update_layout(title="Histórico e Previsão de Fretes (R$/ton)",
                          xaxis_title="Mês/Ano", yaxis_title="R$/ton",
                          xaxis=dict(tickformat="%b/%Y"))
        st.plotly_chart(fig, use_container_width=True)

        if not resumo_futuro.empty:
            st.markdown("#### Faixa Interquartil por Mês (P25–P75)")
            fig_band = go.Figure()
            fig_band.add_trace(go.Scatter(x=resumo_futuro["ms_dt"], y=resumo_futuro["media"],
                                          mode="lines+markers", name="Média prevista"))
            fig_band.add_trace(go.Scatter(x=resumo_futuro["ms_dt"], y=resumo_futuro["p75"],
                                          mode="lines", line=dict(width=0), showlegend=False))
            fig_band.add_trace(go.Scatter(x=resumo_futuro["ms_dt"], y=resumo_futuro["p25"],
                                          fill='tonexty', mode="lines", name="P25–P75",
                                          fillcolor='rgba(255,165,0,0.15)', line=dict(width=0)))
            fig_band.update_layout(xaxis=dict(tickformat="%b/%Y"), yaxis_title="R$/ton")
            st.plotly_chart(fig_band, use_container_width=True)

    # ---- TAB 2: Tabela Mensal
    with tab2:
        st.markdown("#### Resumo Mensal (Horizonte Selecionado)")
        if not resumo_futuro.empty:
            tabela_fmt = resumo_futuro.drop(columns=["ms_dt"]).copy()
            st.dataframe(tabela_fmt.style.format({
                "media": "R$ {:.2f}", "p25": "R$ {:.2f}", "p75": "R$ {:.2f}",
                "minimo": "R$ {:.2f}", "maximo": "R$ {:.2f}", "registros": "{:,.0f}"
            }), use_container_width=True)
            st.download_button("⬇️ Baixar resumo mensal (CSV)",
                               data=tabela_fmt.to_csv(index=False).encode("utf-8"),
                               file_name="resumo_mensal_previsoes.csv", mime="text/csv")
        else:
            st.info("Sem dados no horizonte escolhido.")

    # ---- TAB 3: Centros
    with tab3:
        col_centro = "Centro" if "Centro" in df_result.columns else ("centro" if "centro" in df_result.columns else None)
        if col_centro and not df_futuro.empty:
            st.markdown("#### Maiores médias previstas por Centro (top 15)")
            top = (df_futuro.groupby(col_centro)["pred_r$/ton"]
                   .mean().sort_values(ascending=False).head(15).reset_index())
            st.plotly_chart(px.bar(top, x="pred_r$/ton", y=col_centro, orientation="h"), use_container_width=True)

            st.markdown("#### Distribuição por Centro (top 10 por volume)")
            top10 = df_futuro[col_centro].value_counts().head(10).index
            df_box = df_futuro[df_futuro[col_centro].isin(top10)]
            st.plotly_chart(px.box(df_box, x=col_centro, y="pred_r$/ton"), use_container_width=True)
        else:
            st.info("Sem coluna 'Centro' ou sem dados no horizonte.")

    # ---- TAB 4: Distribuição
    with tab4:
        st.markdown("#### Distribuição das Predições (Horizonte)")
        if not df_futuro.empty:
            st.plotly_chart(px.histogram(df_futuro, x="pred_r$/ton", nbins=50), use_container_width=True)
            st.plotly_chart(px.violin(df_futuro, y="pred_r$/ton", box=True, points=False), use_container_width=True)
        else:
            st.info("Sem dados no horizonte escolhido.")

    # ---- TAB 5: Importância das Features
    with tab5:
        st.markdown("#### Importância das Features (modelo)")
        try:
            importances = getattr(model, "feature_importances_", None)
            if importances is not None:
                imp_df = pd.DataFrame({"feature": feature_order, "importance": importances}).sort_values(
                    "importance", ascending=False).head(20)
                st.plotly_chart(px.bar(imp_df, x="importance", y="feature", orientation="h"), use_container_width=True)
            else:
                st.info("O modelo não expõe importâncias de features.")
        except Exception as e:
            st.info(f"Não foi possível calcular importâncias de features: {e}")

    # ---- TAB 6: Destaques por Mês
    with tab6:
        st.markdown("#### Selecione um mês do horizonte para ver destaques")
        if not resumo_futuro.empty:
            opcoes = resumo_futuro.sort_values("ms_dt")["ms"].tolist()
            mes_escolhido = st.selectbox("Mês", options=opcoes, index=len(opcoes)-1)

            dt_escolhido = resumo_futuro.loc[resumo_futuro["ms"] == mes_escolhido, "ms_dt"].iloc[0]
            df_mes = df_futuro[df_futuro["ms_dt"] == dt_escolhido].copy()
            res_mes = resumo_futuro[resumo_futuro["ms_dt"] == dt_escolhido].iloc[0]

            c1, c2, c3, c4 = st.columns(4)
            with c1:
                st.markdown(f'<div class="kpi-card"><div class="kpi-title">Média do mês</div>'
                            f'<div class="kpi-value">R$ {res_mes["media"]:,.2f}</div></div>', unsafe_allow_html=True)
            with c2:
                st.markdown(f'<div class="kpi-card"><div class="kpi-title">P25 – P75</div>'
                            f'<div class="kpi-value">R$ {res_mes["p25"]:,.2f} – R$ {res_mes["p75"]:,.2f}</div></div>',
                            unsafe_allow_html=True)
            with c3:
                st.markdown(f'<div class="kpi-card"><div class="kpi-title">Mín – Máx</div>'
                            f'<div class="kpi-value">R$ {res_mes["minimo"]:,.2f} – R$ {res_mes["maximo"]:,.2f}</div></div>',
                            unsafe_allow_html=True)
            with c4:
                st.markdown(f'<div class="kpi-card"><div class="kpi-title">Registros</div>'
                            f'<div class="kpi-value">{int(res_mes["registros"]):,}</div></div>', unsafe_allow_html=True)

            st.markdown("---")

            col_centro = "Centro" if "Centro" in df_mes.columns else ("centro" if "centro" in df_mes.columns else None)
            if col_centro and not df_mes.empty:
                st.markdown("##### Top Centros (média prevista no mês)")
                top_mes = (df_mes.groupby(col_centro)["pred_r$/ton"]
                           .mean().sort_values(ascending=False).head(10).reset_index())
                st.plotly_chart(px.bar(top_mes, x="pred_r$/ton", y=col_centro, orientation="h"), use_container_width=True)

            if not df_mes.empty:
                col_h, col_v = st.columns(2)
                with col_h:
                    st.plotly_chart(px.histogram(df_mes, x="pred_r$/ton", nbins=40,
                                                 title=f"Histograma - {mes_escolhido}"), use_container_width=True)
                with col_v:
                    st.plotly_chart(px.violin(df_mes, y="pred_r$/ton", box=True, points=False,
                                              title=f"Violin - {mes_escolhido}"), use_container_width=True)

            st.download_button("⬇️ Baixar linhas do mês (CSV)",
                               data=df_mes.to_csv(index=False).encode("utf-8"),
                               file_name=f"previsoes_{mes_escolhido}.csv", mime="text/csv")
        else:
            st.info("Sem dados no horizonte selecionado para gerar destaques por mês.")

    # Download da previsão completa
    st.markdown("### 💾 Exportar")
    csv_bytes = df_result.to_csv(index=False).encode("utf-8")
    st.download_button("⬇️ Baixar CSV completo com predições",
                       data=csv_bytes, file_name="previsao_fretes_completa.csv", mime="text/csv")