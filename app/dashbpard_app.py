import pandas as pd
import streamlit as st
import plotly.express as px
import os
import gdown
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

GDRIVE_FILE_ID = "HERE YOUR GOOGLE DOC DRIVE ID"

st.set_page_config(page_title="Invitados CompuFest", layout="wide")

st.title("Dashboard CompuFest de Invitados")
st.sidebar.header("Fuente de datos")

refresh = st.sidebar.button("Refrescar datos desde Google Drive")

# ---- Configuration ----
DEFAULT_FILE = os.path.join(BASE_DIR, 'data', 'CompuFest_invitados.xlsx')
LOCAL_CACHE = DEFAULT_FILE


xlsx = DEFAULT_FILE
sheet_name = "Invitados"

@st.cache_data(show_spinner=False, ttl=300)
def download_from_gdrive(file_id: str, output: str):
    url = f"https://drive.google.com/uc?id={file_id}"
    gdown.download(url, output, quiet=False)
    return output

# ---- Load data ----
@st.cache_data(show_spinner=False)
def load_data(path: str, sheet: str) -> pd.DataFrame:
    df = pd.read_excel(path, sheet_name=sheet, engine="openpyxl")
    # normalize column names (optional but helps)
    df.columns = [c.strip() for c in df.columns]
    # Add Excel Row ID (Index starts at 0, header is row 1, so data starts at row 2)
    df["ID Fila Excel"] = df.index + 2
    return df

# Auto-download on first run or when refresh clicked
if refresh:
    download_from_gdrive.clear()
    load_data.clear()

if refresh or not os.path.exists(LOCAL_CACHE):
    with st.spinner("Descargando desde Google Drive..."):
        try:
            download_from_gdrive(GDRIVE_FILE_ID, LOCAL_CACHE)
            st.sidebar.success("✅ Datos actualizados")
        except Exception as e:
            st.sidebar.error(f"Error descargando: {e}")
            st.stop()

try:
    df = load_data(LOCAL_CACHE, sheet_name)
except Exception as e:
    st.error(f"No pude leer el archivo. Error: {e}")
    st.stop()

# ---- Basic cleaning / standardization ----
# Adjust these to match EXACT column names in your file:
COL_NAME = "Nombres y Apellidos"
COL_COMPANY = "Empresa"
COL_SPEC = "Especialización"
COL_PHONE = "Teléfono"
COL_EMAIL = "Correo Electrónico"
COL_ACCEPTED = "¿Tuvo respuesta?"
COL_MODE = "Modalidad"

def norm_yes(x):
    if pd.isna(x):
        return False
    s = str(x).strip().lower()
    return s in {"si", "sí", "yes", "y", "true", "1"}

def norm_mode(x):
    if pd.isna(x):
        return None
    s = str(x).strip().lower()
    if "vir" in s:
        return "Virtual"
    if "pre" in s:
        return "Presencial"

df["_answered"] = df[COL_ACCEPTED].apply(norm_yes) if COL_ACCEPTED in df.columns else False
df["_mode"] = df[COL_MODE].apply(norm_mode) if COL_MODE in df.columns else None

if COL_PHONE in df.columns:
    df[COL_PHONE] = df[COL_PHONE].astype(str)


# ---- Filters ----
st.sidebar.header("Filtros")

df_answered = df.copy()

df_answered = df_answered[df_answered["_answered"] == True]
    

mode_filter = st.sidebar.multiselect(
    "Modalidad",
    options=[m for m in ["Virtual", "Presencial"] if m in set(df_answered["_mode"].dropna())],
    default=[m for m in ["Virtual", "Presencial"] if m in set(df_answered["_mode"].dropna())],
)
if mode_filter:
    df_answered = df_answered[df_answered["_mode"].isin(mode_filter)]

# ---- KPIs ----
column1, column2, column3 = st.columns(3)
column1.metric("Total de confirmados", len(df_answered))
column2.metric("Virtual", int((df_answered["_mode"] == "Virtual").sum()))
column3.metric("Presencial", int((df_answered["_mode"] == "Presencial").sum()))

# ---- Percent chart ----
counts = df_answered["_mode"].value_counts(dropna=False).rename_axis("Modalidad").reset_index(name="Cantidad")
counts = counts[counts["Modalidad"].isin(["Virtual", "Presencial"])]

if len(counts):
    fig = px.pie(counts, names="Modalidad", values="Cantidad", title="Porcentaje Virtual vs Presencial")
    st.plotly_chart(fig, use_container_width=True)

# ---- Tables: accepted virtual vs in-person ----
st.subheader("Aceptados - detalle por modalidad")

cols_to_show = ["ID Fila Excel"] + [c for c in [COL_NAME, COL_COMPANY, COL_SPEC, COL_PHONE, COL_EMAIL, COL_MODE] if c in df.columns]

col_virtual, col_presencial = st.columns(2)

with col_virtual:
    st.markdown("### Virtual")
    df_virtual = df_answered[df_answered["_mode"] == "Virtual"][cols_to_show].sort_values(by=[COL_NAME] if COL_NAME in cols_to_show else None)
    st.dataframe(df_virtual, width='stretch', hide_index=True)

with col_presencial:
    st.markdown("### Presencial")
    df_presencial = df_answered[df_answered["_mode"] == "Presencial"][cols_to_show].sort_values(by=[COL_NAME] if COL_NAME in cols_to_show else None)
    st.dataframe(df_presencial, width='stretch', hide_index=True)



# ---- Download filtered data ----
st.subheader("Exportar")
csv = df_answered[cols_to_show].to_csv(index=False).encode("utf-8")
st.download_button("Descargar CSV", data=csv, file_name="invitados_ComputFest_limpio.csv", mime="text/csv")