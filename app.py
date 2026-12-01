import io
import math
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(
    page_title="Sala Situacional SSU",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="expanded",
)

# --- ESTILOS VISUALES (ALTO CONTRASTE, LETRAS GRANDES Y DISEÑO INSTITUCIONAL) ---
st.markdown(
    """
<style>
    [data-testid="stAppViewContainer"] {
        background: linear-gradient(145deg, #071324 0%, #102A4E 55%, #0B213B 100%);
    }

    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #06101E 0%, #0C1E36 100%);
        border-right: 2px solid rgba(56, 189, 248, 0.35);
    }
    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3 {
        color: #FFFFFF !important;
        font-size: 1.4rem !important;
        font-weight: 800 !important;
        letter-spacing: 0.01em;
    }
    [data-testid="stSidebar"] label,
    [data-testid="stSidebar"] p,
    [data-testid="stSidebar"] span,
    [data-testid="stSidebar"] div {
        color: #F8FAFC;
        font-size: 1.08rem;
    }

    [data-testid="stSidebar"] [data-baseweb="select"] > div {
        background-color: #FFFFFF !important;
        border: 2px solid #38BDF8 !important;
        border-radius: 10px !important;
        min-height: 44px;
    }
    [data-testid="stSidebar"] [data-baseweb="select"] span,
    [data-testid="stSidebar"] [data-baseweb="select"] div,
    [data-testid="stSidebar"] [data-baseweb="select"] input {
        color: #0F172A !important;
        font-weight: 800 !important;
        font-size: 1.08rem !important;
    }
    [data-testid="stSidebar"] [data-baseweb="select"] svg {
        fill: #0F172A !important;
    }

    [data-testid="stPopover"] li,
    [data-baseweb="popover"] li,
    [data-baseweb="popover"] div,
    [data-testid="stPopover"] span {
        color: #0F172A !important;
        font-size: 1.08rem !important;
        font-weight: 600 !important;
    }

    [data-testid="stSidebar"] button {
        background: linear-gradient(90deg, #0284C7 0%, #2563EB 100%) !important;
        color: #FFFFFF !important;
        border: 1px solid rgba(255, 255, 255, 0.25) !important;
        border-radius: 10px !important;
        font-weight: 800 !important;
        font-size: 1.08rem !important;
        padding: 0.65rem 1rem !important;
    }
    [data-testid="stSidebar"] button:hover {
        filter: brightness(1.1);
    }

    .block-container {
        padding-top: 1.4rem;
        padding-bottom: 2.5rem;
    }

    /* Banner principal institucional */
    .hero-banner {
        background: linear-gradient(125deg, #071A34 0%, #1E40AF 52%, #0284C7 100%);
        border-radius: 18px;
        padding: clamp(1.2rem, 2.5vw, 2.1rem) clamp(1.3rem, 3vw, 2.5rem);
        margin-bottom: 1.4rem;
        box-shadow: 0 14px 32px rgba(0, 0, 0, 0.42);
        border: 1.5px solid rgba(125, 211, 252, 0.42);
    }
    .hero-badge {
        display: inline-block;
        background: linear-gradient(90deg, #38BDF8 0%, #60A5FA 100%);
        color: #061326;
        font-size: clamp(0.82rem, 1.1vw, 1rem);
        font-weight: 900;
        letter-spacing: 0.06em;
        text-transform: uppercase;
        padding: 0.35rem 0.9rem;
        border-radius: 999px;
        margin-bottom: 0.7rem;
    }
    .hero-title {
        font-size: clamp(1.7rem, 3.2vw, 3.1rem);
        font-weight: 900;
        color: #FFFFFF !important;
        margin: 0;
        line-height: 1.12;
        letter-spacing: -0.02em;
        text-shadow: 0 3px 12px rgba(0, 0, 0, 0.45);
    }
    .hero-subtitle {
        font-size: clamp(1rem, 1.4vw, 1.28rem);
        color: #E0F2FE !important;
        margin: 0.6rem 0 0 0;
        font-weight: 500;
    }

    /* Semáforo de situación epidemiológica */
    .semaforo-box {
        border-radius: 16px;
        padding: clamp(1rem, 2vw, 1.45rem) clamp(1.1rem, 2.2vw, 1.7rem);
        margin-bottom: 1.4rem;
        display: flex;
        align-items: center;
        justify-content: space-between;
        flex-wrap: wrap;
        gap: 1rem;
        box-shadow: 0 10px 24px rgba(0, 0, 0, 0.35);
        border: 1.5px solid rgba(255, 255, 255, 0.25);
    }
    .semaforo-titulo {
        font-size: clamp(1.12rem, 1.5vw, 1.42rem);
        font-weight: 900;
        margin: 0;
        line-height: 1.3;
        padding-top: 2px;
        letter-spacing: -0.01em;
    }
    .semaforo-detalle {
        font-size: clamp(0.96rem, 1.2vw, 1.16rem);
        margin: 0.38rem 0 0 0;
        line-height: 1.42;
    }
    .semaforo-pill {
        font-weight: 900;
        font-size: clamp(0.95rem, 1.2vw, 1.2rem);
        padding: 0.5rem 1.15rem;
        border-radius: 999px;
        background: rgba(255, 255, 255, 0.2);
        border: 1.5px solid rgba(255, 255, 255, 0.35);
        white-space: nowrap;
    }

    /* Tarjetas KPI adaptables al tamaño de la ventana */
    .kpi-card {
        background-color: #FFFFFF;
        border: 1.5px solid #CBD5E1;
        border-radius: 16px;
        padding: clamp(0.9rem, 1.4vw, 1.25rem) clamp(0.95rem, 1.5vw, 1.45rem);
        min-height: 126px;
        height: auto;
        gap: 0.35rem;
        display: flex;
        flex-direction: column;
        justify-content: space-between;
        box-shadow: 0 10px 22px rgba(0, 0, 0, 0.28);
        overflow-wrap: break-word;
    }
    .kpi-label {
        font-size: clamp(0.78rem, 1vw, 1.02rem);
        font-weight: 900;
        color: #1E293B;
        text-transform: uppercase;
        letter-spacing: 0.03em;
        line-height: 1.2;
    }
    .kpi-value {
        font-size: clamp(1.55rem, 2.5vw, 2.65rem);
        font-weight: 900;
        color: #0F172A;
        line-height: 1.08;
    }
    .kpi-sub {
        font-size: clamp(0.78rem, 0.95vw, 0.96rem);
        font-weight: 700;
        color: #475569;
        line-height: 1.25;
    }
    .kpi-accent-blue { border-top: 6px solid #2563EB; background: linear-gradient(180deg, #EFF6FF 0%, #FFFFFF 38%); }
    .kpi-accent-teal { border-top: 6px solid #0D9488; background: linear-gradient(180deg, #F0FDFA 0%, #FFFFFF 38%); }
    .kpi-accent-amber { border-top: 6px solid #D97706; background: linear-gradient(180deg, #FFFBEB 0%, #FFFFFF 38%); }
    .kpi-accent-indigo { border-top: 6px solid #4F46E5; background: linear-gradient(180deg, #EEF2FF 0%, #FFFFFF 38%); }

    /* Títulos de sección grandes */
    .section-title {
        font-size: clamp(1.2rem, 1.8vw, 1.8rem);
        font-weight: 900;
        color: #FFFFFF;
        margin-top: 1.85rem;
        margin-bottom: 0.95rem;
        padding: 0.35rem 0.95rem;
        background: linear-gradient(90deg, rgba(56, 189, 248, 0.16) 0%, rgba(56, 189, 248, 0.02) 100%);
        border-left: 6px solid #38BDF8;
        border-radius: 0 10px 10px 0;
        letter-spacing: -0.01em;
    }

    /* Cuadrados amplios y adaptables a la izquierda */
    .zona-tall-card {
        border-radius: 15px;
        padding: clamp(0.85rem, 1.3vw, 1.15rem) clamp(0.9rem, 1.4vw, 1.3rem);
        min-height: 155px;
        height: auto;
        gap: 0.3rem;
        display: flex;
        flex-direction: column;
        justify-content: space-between;
        border: 1.5px solid rgba(15, 23, 42, 0.14);
        border-left: 9px solid #64748B;
        box-shadow: 0 8px 18px rgba(0, 0, 0, 0.26);
        overflow-wrap: break-word;
    }
    .zona-tall-label {
        font-size: clamp(0.8rem, 1vw, 1.02rem);
        font-weight: 900;
        text-transform: uppercase;
        color: #0F172A;
        letter-spacing: 0.03em;
        line-height: 1.2;
    }
    .zona-tall-num {
        font-size: clamp(1.7rem, 2.7vw, 2.85rem);
        font-weight: 900;
        color: #0F172A;
        line-height: 1.08;
    }
    .zona-tall-sub {
        font-size: clamp(0.8rem, 0.95vw, 0.96rem);
        font-weight: 700;
        color: #334155;
        line-height: 1.2;
    }

    /* Ocultar menú de 3 puntitos y barra flotante en encabezados/tablas */
    [data-testid="stElementToolbar"],
    [data-testid="stDataFrame"] [data-testid="stHeaderActionElements"],
    [data-testid="stDataFrame"] button[title="Column actions"],
    [data-testid="stDataFrame"] button[aria-label*="column"],
    [data-testid="stDataFrame"] [class*="menu"],
    div[data-testid="stDataFrame"] > div:first-child > div:last-child {
        display: none !important;
        visibility: hidden !important;
        pointer-events: none !important;
    }

    [data-testid="stDataFrame"] {
        font-size: 1.08rem !important;
        border-radius: 14px;
        overflow: hidden;
        box-shadow: 0 10px 24px rgba(0, 0, 0, 0.28);
    }
    [data-testid="stDownloadButton"] button {
        background: linear-gradient(90deg, #0284C7 0%, #1D4ED8 100%) !important;
        color: #FFFFFF !important;
        border: 1px solid rgba(255, 255, 255, 0.22) !important;
        font-size: 1.08rem !important;
        font-weight: 800 !important;
        padding: 0.7rem 1.2rem !important;
        border-radius: 10px !important;
        width: 100%;
    }
    [data-testid="stDownloadButton"] button:hover {
        filter: brightness(1.08);
    }

    .footer-institucional {
        margin-top: 2.2rem;
        padding: 1rem 1.4rem;
        border-radius: 12px;
        background: rgba(15, 23, 42, 0.65);
        border: 1px solid rgba(148, 163, 184, 0.25);
        color: #CBD5E1;
        font-size: 0.98rem;
        text-align: center;
    }
</style>
""",
    unsafe_allow_html=True,
)

# --- CONFIGURACIÓN DE GOOGLE SHEETS ---
SHEET_ID = "1GXLdGgpRksDxSb1VJId92--uibUb-hUDDKn4il65q3A"
HOJA_REGISTRO = "REGISTRO_CASOS"

PATOLOGIAS = {
    "Infecciones Respiratorias Agudas": {"col": "IRA", "codigo": "IRA"},
    "Neumonías": {"col": "Neumonias", "codigo": "NEU"},
    "Enfermedades Diarreicas Agudas": {"col": "EDA", "codigo": "EDA"},
    "COVID-19": {"col": "COVID19", "codigo": "COVID-19"},
}


def _limpiar_numero(serie: pd.Series) -> pd.Series:
    if serie.dtype == object:
        serie = serie.astype(str).str.replace(",", ".", regex=False).str.strip()
        serie = serie.replace({"": None, "nan": None, "None": None})
    return pd.to_numeric(serie, errors="coerce")


def _calcular_escala_eje_y(max_valor: float) -> tuple[int, int]:
    """Devuelve (techo_eje_y, paso_dtick) adaptado al tamaño real de los datos."""
    valor = max(float(max_valor or 0.0), 1.0)
    con_margen = valor * 1.18

    if con_margen <= 15:
        paso = 2
    elif con_margen <= 30:
        paso = 5
    elif con_margen <= 80:
        paso = 10
    elif con_margen <= 200:
        paso = 25
    elif con_margen <= 500:
        paso = 50
    else:
        paso = int(math.ceil((con_margen / 8.0) / 50.0) * 50)

    techo = int(math.ceil(con_margen / paso) * paso)
    return max(techo, paso * 3), paso


@st.cache_data(ttl=600)
def cargar_registro_casos(sheet_id: str, hoja: str) -> pd.DataFrame:
    """Lee la pestaña única REGISTRO_CASOS desde Google Sheets."""
    url = f"https://docs.google.com/spreadsheets/d/{sheet_id}/export?format=xlsx"
    excel = pd.ExcelFile(url)

    hoja_objetivo = hoja if hoja in excel.sheet_names else excel.sheet_names[0]
    df = pd.read_excel(excel, sheet_name=hoja_objetivo)
    df.columns = [str(c).strip() for c in df.columns]

    renames = {
        "Año": "Anio",
        "ANIO": "Anio",
        "SEMANA": "Semana",
        "NEUMONÍAS": "Neumonias",
        "Neumonias": "Neumonias",
        "COVID-19": "COVID19",
    }
    df = df.rename(columns=renames)

    df["Anio"] = _limpiar_numero(df["Anio"]).astype("Int64")
    df["Semana"] = _limpiar_numero(df["Semana"]).astype("Int64")

    for col_info in PATOLOGIAS.values():
        c = col_info["col"]
        df[c] = _limpiar_numero(df[c]) if c in df.columns else pd.NA

    if "Observaciones" not in df.columns:
        df["Observaciones"] = ""
    else:
        df["Observaciones"] = df["Observaciones"].fillna("").astype(str).str.strip()

    df = df.dropna(subset=["Anio", "Semana"]).copy()
    df["Anio"] = df["Anio"].astype(int)
    df["Semana"] = df["Semana"].astype(int)
    df = df[df["Semana"].between(1, 52)].copy()

    return df.sort_values(["Anio", "Semana"]).reset_index(drop=True)


def construir_canal_endemico(
    df_registro: pd.DataFrame,
    anio_objetivo: int,
    col_patologia: str,
    ventana_anios: int = 5,
) -> pd.DataFrame:
    """Calcula Q1, Q2, Q3 y zonas encimadas: Éxito=Q1, Seguridad=Q1+Q2, Alerta=Q1+Q2+Q3."""
    anios_previos = list(range(anio_objetivo - ventana_anios, anio_objetivo))
    hist = df_registro[df_registro["Anio"].isin(anios_previos)][["Semana", col_patologia]].rename(
        columns={col_patologia: "Casos_Hist"}
    )

    actual = df_registro[df_registro["Anio"] == anio_objetivo][["Semana", col_patologia, "Observaciones"]].rename(
        columns={col_patologia: "Casos_Actuales"}
    )

    base_semanas = pd.DataFrame({"Semana": list(range(1, 53))})

    def _umbrales_semana(serie: pd.Series) -> pd.Series:
        vals = sorted(pd.to_numeric(serie, errors="coerce").dropna().tolist())
        n = len(vals)
        if n == 0:
            return pd.Series({"Q1": pd.NA, "Q2": pd.NA, "Q3": pd.NA})
        if n >= 5:
            return pd.Series({
                "Q1": float(vals[1]),
                "Q2": float(vals[2]),
                "Q3": float(vals[3]),
            })
        s = pd.Series(vals, dtype=float)
        return pd.Series({
            "Q1": float(s.quantile(0.25, interpolation="linear")),
            "Q2": float(s.quantile(0.50, interpolation="linear")),
            "Q3": float(s.quantile(0.75, interpolation="linear")),
        })

    if not hist.empty and hist["Casos_Hist"].notna().any():
        cuartiles = hist.groupby("Semana")["Casos_Hist"].apply(_umbrales_semana).unstack().reset_index()
    else:
        cuartiles = pd.DataFrame({"Semana": list(range(1, 53)), "Q1": pd.NA, "Q2": pd.NA, "Q3": pd.NA})

    canal = base_semanas.merge(cuartiles, on="Semana", how="left").merge(actual, on="Semana", how="left")
    canal["Q1"] = pd.to_numeric(canal["Q1"], errors="coerce")
    canal["Q2"] = pd.to_numeric(canal["Q2"], errors="coerce")
    canal["Q3"] = pd.to_numeric(canal["Q3"], errors="coerce")
    canal["Casos_Actuales"] = pd.to_numeric(canal["Casos_Actuales"], errors="coerce")
    canal["Observaciones"] = canal["Observaciones"].fillna("").astype(str)

    q1_num = canal["Q1"].fillna(0)
    q2_num = canal["Q2"].fillna(0)
    q3_num = canal["Q3"].fillna(0)

    canal["Z_Exito"] = q1_num
    canal["Z_Seguridad"] = q1_num + q2_num
    canal["Z_Alerta"] = q1_num + q2_num + q3_num

    def _clasificar(fila):
        casos = fila["Casos_Actuales"]
        if pd.isna(casos):
            return None
        if pd.notna(fila["Z_Alerta"]) and casos > fila["Z_Alerta"]:
            return "Epidemia"
        if pd.notna(fila["Z_Seguridad"]) and casos > fila["Z_Seguridad"]:
            return "Alarma"
        if pd.notna(fila["Z_Exito"]) and casos > fila["Z_Exito"]:
            return "Seguridad"
        return "Éxito"

    canal["Clasificacion"] = canal.apply(_clasificar, axis=1)
    return canal.sort_values("Semana").reset_index(drop=True)


def construir_tabla_resumen_semanal(df_semanas: pd.DataFrame, anio: int) -> pd.DataFrame:
    """Construye tabla limpia solo con Semana EP, Casos {anio} y Clasificación."""
    df_base = df_semanas[["Semana", "Casos_Actuales", "Clasificacion"]].copy()
    df_base["Clasificacion_Limpia"] = df_base.apply(
        lambda r: "—" if pd.isna(r["Casos_Actuales"]) else (r["Clasificacion"] or "—"),
        axis=1,
    )
    return pd.DataFrame(
        {
            "Semana EP": df_base["Semana"].astype(int),
            f"Casos {anio}": df_base["Casos_Actuales"].apply(lambda v: "" if pd.isna(v) else int(round(v))),
            "Clasificación": df_base["Clasificacion_Limpia"],
        }
    )


def renderizar_tabla_estilizada(tabla: pd.DataFrame, col_casos: str, altura: int = 380):
    """Renderiza una tabla limpia sin menú de columnas y coloreada según la clasificación."""

    def _pintar_fila(row):
        if row[col_casos] == "" or pd.isna(row[col_casos]):
            return ["background-color: #FFFFFF; color: #475569; font-size: 15px;" for _ in row]

        estado = str(row["Clasificación"]).lower()
        if "epidemia" in estado:
            bg = "#FCA5A5"
        elif "alarma" in estado:
            bg = "#FDBA74"
        elif "seguridad" in estado:
            bg = "#FDE047"
        elif "éxito" in estado or "exito" in estado:
            bg = "#6EE7B7"
        else:
            bg = "#FFFFFF"

        return [f"background-color: {bg}; color: #0F172A; font-weight: 700; font-size: 15px;" for _ in row]

    st.dataframe(
        tabla.style.apply(_pintar_fila, axis=1),
        use_container_width=True,
        hide_index=True,
        height=altura,
        column_config={
            "Semana EP": st.column_config.NumberColumn("Semana EP", disabled=True),
            col_casos: st.column_config.TextColumn(col_casos, disabled=True),
            "Clasificación": st.column_config.TextColumn("Clasificación", disabled=True),
        },
    )


try:
    df_maestro = cargar_registro_casos(SHEET_ID, HOJA_REGISTRO)
except Exception as e:
    st.error(f"No se pudo conectar con la fuente de datos o leer '{HOJA_REGISTRO}'. Detalle: {e}")
    st.stop()

cols_patologias = [info["col"] for info in PATOLOGIAS.values()]
df_con_datos = df_maestro[df_maestro[cols_patologias].notna().any(axis=1)]
anios_disponibles = sorted(df_con_datos["Anio"].unique().tolist(), reverse=True)

if not anios_disponibles:
    st.warning("Aún no existen registros de casos cargados para mostrar.")
    st.stop()

# --- BARRA LATERAL ---
with st.sidebar:
    st.markdown("### Filtros de vigilancia")

    anio_seleccionado = st.selectbox(
        "Gestión / Año a evaluar",
        options=anios_disponibles,
        index=0,
    )

    patologia = st.selectbox(
        "Seleccione una patología",
        options=list(PATOLOGIAS.keys()),
    )

    rango_semanas = st.slider(
        "Rango de semanas epidemiológicas",
        min_value=1,
        max_value=52,
        value=(1, 52),
        step=1,
    )

    mostrar_mediana = st.checkbox("Mostrar línea de mediana histórica (Q2)", value=True)

    st.divider()
    st.caption(f"Ventana histórica: {int(anio_seleccionado)-5}–{int(anio_seleccionado)-1}")
    st.caption(f"Código: {PATOLOGIAS[patologia]['codigo']}")

    if st.button("Actualizar datos", use_container_width=True):
        st.cache_data.clear()
        st.rerun()

col_pat = PATOLOGIAS[patologia]["col"]
codigo_pat = PATOLOGIAS[patologia]["codigo"]

canal_completo = construir_canal_endemico(
    df_registro=df_maestro,
    anio_objetivo=int(anio_seleccionado),
    col_patologia=col_pat,
    ventana_anios=5,
)

datos = canal_completo[canal_completo["Semana"].between(rango_semanas[0], rango_semanas[1])].copy()

ult_reporte = datos[datos["Casos_Actuales"].notna()]
if not ult_reporte.empty:
    ultima_fila = ult_reporte.iloc[-1]
    ult_sem = int(ultima_fila["Semana"])
    ult_casos = int(round(ultima_fila["Casos_Actuales"]))
    ult_clasif = str(ultima_fila.get("Clasificacion") or "—")
    ult_q2 = ultima_fila.get("Z_Seguridad", None)
    ult_q3 = ultima_fila.get("Z_Alerta", None)
else:
    ult_sem, ult_casos, ult_clasif = 0, 0, "Sin registro"
    ult_q2, ult_q3 = None, None

# --- ENCABEZADO ---
st.markdown(
    f"""
<div class="hero-banner">
    <div class="hero-badge">Vigilancia Epidemiológica · Gestión {anio_seleccionado}</div>
    <h1 class="hero-title">SALA SITUACIONAL DE SALUD</h1>
    <p class="hero-subtitle">Monitoreo semanal de canales endémicos y comportamiento epidemiológico</p>
</div>
""",
    unsafe_allow_html=True,
)

# --- SEMÁFORO DE SITUACIÓN EPIDEMIOLÓGICA (TONO INSTITUCIONAL) ---
if ult_sem > 0:
    clasif_lower = ult_clasif.lower()
    if "epidemia" in clasif_lower:
        bg_sem, txt_sem, border_sem, badge_txt = "#7F1D1D", "#FEF2F2", "#F87171", "EPIDEMIA"
        interpretacion_clinica = (
            "Los casos registrados superan el umbral epidémico esperado para el periodo; "
            "se recomienda fortalecer la vigilancia epidemiológica y la capacidad de atención."
        )
    elif "alarma" in clasif_lower:
        bg_sem, txt_sem, border_sem, badge_txt = "#78350F", "#FFFBEB", "#FBBF24", "ALARMA"
        interpretacion_clinica = (
            "Se observa un incremento superior a la mediana histórica esperada; "
            "conviene mantener seguimiento semanal estrecho y prevención oportuna."
        )
    elif "seguridad" in clasif_lower:
        bg_sem, txt_sem, border_sem, badge_txt = "#713F12", "#FEFCE8", "#FACC15", "SEGURIDAD"
        interpretacion_clinica = (
            "El comportamiento de casos se ubica dentro del rango habitual esperado "
            "para la temporada según el historial de referencia."
        )
    else:
        bg_sem, txt_sem, border_sem, badge_txt = "#064E3B", "#ECFDF5", "#34D399", "ÉXITO"
        interpretacion_clinica = (
            "Los casos se encuentran por debajo del nivel basal habitual, "
            "reflejando un comportamiento favorable en el periodo evaluado."
        )

    q1_val = int(round(ultima_fila["Z_Exito"])) if pd.notna(ultima_fila.get("Z_Exito")) else None
    q2_val = int(round(ult_q2)) if pd.notna(ult_q2) else None
    q3_val = int(round(ult_q3)) if pd.notna(ult_q3) else None

    if "epidemia" in clasif_lower and q3_val is not None:
        dif = ult_casos - q3_val
        pct = f" (+{round((dif / q3_val) * 100)}%)" if q3_val > 0 else ""
        resumen_corte = (
            f"<strong>{ult_casos} casos</strong> en <strong>SE {ult_sem:02d}</strong> "
            f"(<strong>+{dif} casos</strong>{pct} por encima del umbral epidémico de referencia <strong>{q3_val}</strong>)."
        )
    elif "alarma" in clasif_lower and q2_val is not None:
        dif = ult_casos - q2_val
        pct = f" (+{round((dif / q2_val) * 100)}%)" if q2_val > 0 else ""
        resumen_corte = (
            f"<strong>{ult_casos} casos</strong> en <strong>SE {ult_sem:02d}</strong> "
            f"(<strong>+{dif} casos</strong>{pct} respecto a la mediana histórica de referencia <strong>{q2_val}</strong>)."
        )
    elif "seguridad" in clasif_lower and q1_val is not None and q2_val is not None:
        resumen_corte = (
            f"<strong>{ult_casos} casos</strong> en <strong>SE {ult_sem:02d}</strong>, "
            f"dentro de la franja habitual de referencia (<strong>{q1_val} a {q2_val} casos</strong>)."
        )
    else:
        ref_txt = f"por debajo del límite inferior de referencia (<strong>{q1_val} casos</strong>)" if q1_val is not None else "en niveles favorables"
        resumen_corte = (
            f"<strong>{ult_casos} casos</strong> en <strong>SE {ult_sem:02d}</strong>, "
            f"{ref_txt}."
        )

    st.markdown(
        f"""
    <div class="semaforo-box" style="background-color: {bg_sem}; color: {txt_sem}; border-left: 8px solid {border_sem};">
        <div style="flex: 1; min-width: 280px;">
            <p class="semaforo-titulo">
                Situación epidemiológica · {patologia} (Gestión {anio_seleccionado})
            </p>
            <p class="semaforo-detalle">
                <strong>Último reporte:</strong> {resumen_corte}
            </p>
            <p class="semaforo-detalle" style="opacity: 0.96;">
                {interpretacion_clinica}
            </p>
        </div>
        <div class="semaforo-pill">
            Zona: {badge_txt}
        </div>
    </div>
    """,
        unsafe_allow_html=True,
    )

# --- INDICADORES (KPIs) ---
total_casos = int(round(datos["Casos_Actuales"].fillna(0).sum()))
semanas_transcurridas = len(datos[datos["Casos_Actuales"].notna()]["Semana"].dropna().unique())
semanas_sobre_seguridad = len(
    datos[
        datos["Casos_Actuales"].notna()
        & datos["Z_Seguridad"].notna()
        & (datos["Casos_Actuales"] > datos["Z_Seguridad"])
    ]["Semana"].dropna().unique()
)
promedio_semanal = (
    round(float(datos["Casos_Actuales"].dropna().mean()), 1) if semanas_transcurridas > 0 else 0.0
)

c1, c2, c3, c4 = st.columns(4)
with c1:
    st.markdown(
        f"""
        <div class="kpi-card kpi-accent-blue">
            <div class="kpi-label">Total de casos</div>
            <div class="kpi-value">{total_casos:,}</div>
            <div class="kpi-sub">Gestión {anio_seleccionado}</div>
        </div>
        """.replace(",", " "),
        unsafe_allow_html=True,
    )
with c2:
    st.markdown(
        f"""
        <div class="kpi-card kpi-accent-teal">
            <div class="kpi-label">Semanas reportadas</div>
            <div class="kpi-value">{semanas_transcurridas}</div>
            <div class="kpi-sub">Con registro válido</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
with c3:
    st.markdown(
        f"""
        <div class="kpi-card kpi-accent-amber">
            <div class="kpi-label">Sobre seguridad (Q2)</div>
            <div class="kpi-value">{semanas_sobre_seguridad}</div>
            <div class="kpi-sub">Semanas en Alarma / Epidemia</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
with c4:
    st.markdown(
        f"""
        <div class="kpi-card kpi-accent-indigo">
            <div class="kpi-label">Promedio semanal</div>
            <div class="kpi-value">{promedio_semanal}</div>
            <div class="kpi-sub">Casos por semana</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

# --- CANAL ENDÉMICO (ESCALA AUTOMÁTICA EN EJE Y SEGÚN PATOLOGÍA) ---
st.markdown(
    f'<div class="section-title">Fig. 1: CANAL ENDÉMICO DE {patologia.upper()}, SSU LA PAZ, GESTIÓN {anio_seleccionado}</div>',
    unsafe_allow_html=True,
)

max_y = max(
    float(datos["Z_Alerta"].max() or 0.0),
    float(datos["Casos_Actuales"].max() or 0.0),
)
techo_eje_y, paso_eje_y = _calcular_escala_eje_y(max_y)

fig = go.Figure()

fig.add_trace(
    go.Scatter(
        x=datos["Semana"],
        y=datos["Z_Alerta"],
        name="Z. ALERTA",
        mode="lines",
        line=dict(color="#F97316", width=1.6),
        fill="tozeroy",
        fillcolor="rgba(251, 146, 60, 0.35)",
        hoverinfo="skip",
        hovertemplate=None,
    )
)

fig.add_trace(
    go.Scatter(
        x=datos["Semana"],
        y=datos["Z_Seguridad"],
        name="Z. SEGURIDAD",
        mode="lines",
        line=dict(color="#EAB308", width=1.6),
        fill="tozeroy",
        fillcolor="rgba(253, 224, 71, 0.55)",
        hoverinfo="skip",
        hovertemplate=None,
    )
)

fig.add_trace(
    go.Scatter(
        x=datos["Semana"],
        y=datos["Z_Exito"],
        name="Z. ÉXITO",
        mode="lines",
        line=dict(color="#84CC16", width=1.6),
        fill="tozeroy",
        fillcolor="rgba(163, 230, 53, 0.50)",
        hoverinfo="skip",
        hovertemplate=None,
    )
)

fig.add_trace(
    go.Scatter(
        x=datos["Semana"],
        y=datos["Casos_Actuales"],
        name=f"G- {anio_seleccionado}",
        mode="lines+markers",
        connectgaps=False,
        line=dict(color="#0099FF", width=3),
        marker=dict(
            symbol="diamond",
            size=8.5,
            color="#0099FF",
            line=dict(color="#0055AA", width=1.2),
        ),
        hovertemplate="<b>Semana epidemiológica: %{x}</b><br>Cantidad de casos: %{y:.0f}<extra></extra>",
    )
)

fig.update_layout(
    dragmode=False,
    xaxis=dict(
        title=dict(text="SEMANAS EPIDEMIOLOGICAS", font=dict(size=14, color="#0F172A", family="Arial")),
        tickfont=dict(size=11.5, color="#0F172A"),
        tickmode="linear",
        tick0=rango_semanas[0],
        dtick=1,
        tickangle=-90 if (rango_semanas[1] - rango_semanas[0]) >= 25 else 0,
        range=[rango_semanas[0] - 0.3, rango_semanas[1] + 0.3],
        fixedrange=True,
        showgrid=False,
        zeroline=True,
        zerolinecolor="#94A3B8",
        zerolinewidth=1,
    ),
    yaxis=dict(
        title=dict(text="NRO DE CASOS", font=dict(size=14, color="#0F172A", family="Arial")),
        tickfont=dict(size=12, color="#0F172A"),
        tickmode="linear",
        tick0=0,
        dtick=paso_eje_y,
        range=[0, techo_eje_y],
        fixedrange=True,
        showgrid=True,
        gridcolor="#E2E8F0",
        zeroline=True,
        zerolinecolor="#94A3B8",
        zerolinewidth=1,
    ),
    legend=dict(
        orientation="h",
        yanchor="top",
        y=-0.22,
        xanchor="center",
        x=0.5,
        font=dict(size=12.5, color="#0F172A"),
        bgcolor="rgba(255,255,255,0)",
        itemclick=False,
        itemdoubleclick=False,
    ),
    hoverlabel=dict(bgcolor="#FFFFFF", bordercolor="#0F172A", font=dict(size=15, color="#0F172A")),
    plot_bgcolor="#FFFFFF",
    paper_bgcolor="#FFFFFF",
    font=dict(color="#0F172A", size=12),
    hovermode="closest",
    height=510,
    margin=dict(l=55, r=25, t=25, b=95),
)

st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

# --- BARRAS SEMANALES + MEDIANA HISTÓRICA (Q2) ---
st.markdown(
    f'<div class="section-title">Casos semanales vs. mediana histórica (Q2) · Gestión {anio_seleccionado} — {patologia}</div>',
    unsafe_allow_html=True,
)

datos_anio = datos[datos["Casos_Actuales"].notna()].copy()
datos_anio["Etiqueta_SE"] = datos_anio["Semana"].apply(lambda s: f"SE {int(s):02d}")
datos_anio["Casos_Entero"] = datos_anio["Casos_Actuales"].round(0).astype(int)

max_q2_vis = float(datos_anio["Z_Seguridad"].max()) if mostrar_mediana and not datos_anio.empty and datos_anio["Z_Seguridad"].notna().any() else 0.0
max_val_barras = max(int(datos_anio["Casos_Entero"].max()) if not datos_anio.empty else 10, int(round(max_q2_vis)))

fig_barras = go.Figure()
fig_barras.add_trace(
    go.Bar(
        x=datos_anio["Etiqueta_SE"],
        y=datos_anio["Casos_Entero"],
        text=datos_anio["Casos_Entero"],
        textposition="outside",
        textfont=dict(color="#0F172A", size=14, family="Arial"),
        marker=dict(color="#2563EB", line=dict(color="#1E3A8A", width=1.2)),
        name=f"Casos {anio_seleccionado}",
        hovertemplate="<b>%{x}</b><br>Casos registrados: %{y}<extra></extra>",
    )
)

if mostrar_mediana and not datos_anio.empty and datos_anio["Z_Seguridad"].notna().any():
    fig_barras.add_trace(
        go.Scatter(
            x=datos_anio["Etiqueta_SE"],
            y=datos_anio["Z_Seguridad"].round(1),
            name="Referencia Seguridad (Q1+Q2)",
            mode="lines+markers",
            line=dict(color="#D97706", width=3.2, dash="dash"),
            marker=dict(size=7.5, color="#D97706"),
            hovertemplate="<b>%{x}</b><br>Seguridad (Q1+Q2): %{y:.1f}<extra></extra>",
        )
    )

fig_barras.update_layout(
    dragmode=False,
    xaxis=dict(
        title=dict(text=f"Semana epidemiológica (Gestión {anio_seleccionado})", font=dict(size=15, color="#0F172A")),
        tickfont=dict(size=13.5, color="#0F172A"),
        fixedrange=True,
        showgrid=False,
        tickangle=-35 if len(datos_anio) > 15 else 0,
    ),
    yaxis=dict(
        title=dict(text="Número de casos", font=dict(size=15, color="#0F172A")),
        tickfont=dict(size=14, color="#0F172A"),
        fixedrange=True,
        showgrid=True,
        gridcolor="#E2E8F0",
        rangemode="tozero",
        range=[0, max_val_barras * 1.2 + 1],
    ),
    legend=dict(
        orientation="h",
        yanchor="bottom",
        y=1.03,
        xanchor="right",
        x=1,
        font=dict(size=14.5, color="#0F172A"),
        bgcolor="#F8FAFC",
        bordercolor="#CBD5E1",
        borderwidth=1,
        itemclick=False,
        itemdoubleclick=False,
    ),
    plot_bgcolor="#FFFFFF",
    paper_bgcolor="#FFFFFF",
    font=dict(color="#0F172A", size=14),
    height=430,
    margin=dict(l=30, r=30, t=52, b=50),
)

st.plotly_chart(fig_barras, use_container_width=True, config={"displayModeBar": False})

# --- CUADRADOS GRANDES A LA IZQUIERDA IGUALANDO LA ALTURA DE LA TABLA A LA DERECHA ---
st.markdown(
    f'<div class="section-title">Detalle semanal y clasificación endémica — {patologia} ({anio_seleccionado})</div>',
    unsafe_allow_html=True,
)

clasif_serie = datos_anio["Clasificacion"].fillna("").astype(str).str.lower()
cnt_exito = int(clasif_serie.str.contains("éxito|exito").sum())
cnt_seguridad = int(clasif_serie.str.contains("seguridad").sum())
cnt_alarma = int(clasif_serie.str.contains("alarma").sum())
cnt_epidemia = int(clasif_serie.str.contains("epidemia").sum())

col_izq, col_der = st.columns([4.2, 5.8], gap="large")

with col_izq:
    fila_z1, fila_z2 = st.columns(2, gap="medium")
    with fila_z1:
        st.markdown(
            f'<div class="zona-tall-card" style="background: linear-gradient(180deg, #ECFDF5 0%, #FFFFFF 55%); border-left-color: #16A34A;"><div class="zona-tall-label">Éxito</div><div class="zona-tall-num">{cnt_exito}</div><div class="zona-tall-sub">Semanas</div></div>',
            unsafe_allow_html=True,
        )
    with fila_z2:
        st.markdown(
            f'<div class="zona-tall-card" style="background: linear-gradient(180deg, #FEFCE8 0%, #FFFFFF 55%); border-left-color: #CA8A04;"><div class="zona-tall-label">Seguridad</div><div class="zona-tall-num">{cnt_seguridad}</div><div class="zona-tall-sub">Semanas</div></div>',
            unsafe_allow_html=True,
        )

    st.markdown("<div style='height: 0.75rem;'></div>", unsafe_allow_html=True)

    fila_z3, fila_z4 = st.columns(2, gap="medium")
    with fila_z3:
        st.markdown(
            f'<div class="zona-tall-card" style="background: linear-gradient(180deg, #FFF7ED 0%, #FFFFFF 55%); border-left-color: #EA580C;"><div class="zona-tall-label">Alarma</div><div class="zona-tall-num">{cnt_alarma}</div><div class="zona-tall-sub">Semanas</div></div>',
            unsafe_allow_html=True,
        )
    with fila_z4:
        st.markdown(
            f'<div class="zona-tall-card" style="background: linear-gradient(180deg, #FEF2F2 0%, #FFFFFF 55%); border-left-color: #DC2626;"><div class="zona-tall-label">Epidemia</div><div class="zona-tall-num">{cnt_epidemia}</div><div class="zona-tall-sub">Semanas</div></div>',
            unsafe_allow_html=True,
        )

col_casos_label = f"Casos {anio_seleccionado}"
tabla_detalle = construir_tabla_resumen_semanal(datos, int(anio_seleccionado))

with col_der:
    renderizar_tabla_estilizada(tabla_detalle, col_casos_label, altura=380)

# --- DESCARGA CSV Y EXCEL ---
st.markdown('<div class="section-title">Exportar datos filtrados</div>', unsafe_allow_html=True)

nombre_base = f"{codigo_pat}_SE{rango_semanas[0]:02d}_a_SE{rango_semanas[1]:02d}_{anio_seleccionado}"
csv_bytes = tabla_detalle.to_csv(index=False).encode("utf-8-sig")

buffer_excel = io.BytesIO()
with pd.ExcelWriter(buffer_excel, engine="openpyxl") as writer:
    tabla_detalle.to_excel(writer, index=False, sheet_name="Datos_Filtrados")
buffer_excel.seek(0)

col_dl1, col_dl2 = st.columns(2, gap="medium")
with col_dl1:
    st.download_button(
        label="Descargar CSV",
        data=csv_bytes,
        file_name=f"{nombre_base}.csv",
        mime="text/csv",
    )
with col_dl2:
    st.download_button(
        label="Descargar Excel (.xlsx)",
        data=buffer_excel.getvalue(),
        file_name=f"{nombre_base}.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    )

st.markdown(
    f"""
<div class="footer-institucional">
    Sala Situacional de Salud · Vigilancia Epidemiológica ({codigo_pat}) · Gestión {anio_seleccionado}
</div>
""",
    unsafe_allow_html=True,
)
