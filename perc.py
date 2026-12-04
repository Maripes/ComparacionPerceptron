import streamlit as st
import xml.etree.ElementTree as ET
import pandas as pd
import io
from collections import OrderedDict
import re
import numpy as np
import openpyxl
from openpyxl.styles import PatternFill, Font
 
# --- CONFIGURACIÓN DE PÁGINA ---
st.set_page_config(page_title="Convertir TXT Perceptron a Excel", layout="wide")
 
# --- ESTILO GLOBAL ---
st.markdown("""
<style>

/* =========================================================
   CONFIGURACIÓN GENERAL
========================================================= */

.stApp {
    background-color: #f5f6f8;
    color: #1f2937;
}

.main {
    background-color: #f5f6f8;
}

body {
    background-color: #f5f6f8;
    color: #1f2937;
    font-family: 'Poppins', sans-serif;
}

.block-container {
    max-width: 1500px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}


/* =========================================================
   ENCABEZADOS
========================================================= */

h1, h2, h3, h4 {
    color: #1f2937 !important;
    font-weight: 700 !important;
}


/* =========================================================
   ENCABEZADO PRINCIPAL
========================================================= */

.app-header {
    background: linear-gradient(
        135deg,
        #ffffff,
        #eef0f3
    );

    border: 1px solid #d9dde3;
    border-left: 5px solid #f2b705;

    border-radius: 14px;

    padding: 22px 28px;
    margin-bottom: 28px;

    box-shadow:
        0 4px 15px rgba(0,0,0,0.08);
}

.app-title {
    font-size: 30px;
    font-weight: 700;
    color: #1f2937;
}

.app-subtitle {
    font-size: 15px;
    color: #6b7280;
    margin-top: 7px;
}


/* =========================================================
   TÍTULOS DE SECCIÓN
========================================================= */

.section-title {
    text-align: center;

    font-size: 18px;
    font-weight: 700;

    color: #374151;

    margin-top: 25px;
    margin-bottom: 18px;
}


/* =========================================================
   FILE UPLOADER
========================================================= */

div[data-testid="stFileUploader"] {
    background-color: #ffffff !important;

    border: 2px dashed #cfd4da !important;

    border-radius: 14px !important;

    padding: 18px !important;

    transition: all 0.25s ease;

    box-shadow:
        0 2px 8px rgba(0,0,0,0.04);
}

div[data-testid="stFileUploader"]:hover {

    border-color: #f2b705 !important;

    background-color: #fffdf5 !important;

    box-shadow:
        0 4px 15px rgba(242,183,5,0.12);
}

div[data-testid="stFileUploader"] label {

    color: #374151 !important;

    font-weight: 600 !important;
}


/* =========================================================
   MÉTRICAS
========================================================= */

div[data-testid="stMetric"] {

    background-color: #ffffff !important;

    border: 1px solid #dfe3e8 !important;

    border-radius: 12px !important;

    padding: 14px !important;

    box-shadow:
        0 3px 12px rgba(0,0,0,0.06);

    transition: all 0.2s ease;
}

div[data-testid="stMetric"]:hover {

    border-color: #f2b705 !important;

    box-shadow:
        0 5px 18px rgba(242,183,5,0.12);

    transform: translateY(-1px);
}

div[data-testid="stMetricLabel"] {

    font-size: 14px !important;

    color: #6b7280 !important;

    font-weight: 500 !important;
}

div[data-testid="stMetricValue"] {

    font-size: 28px !important;

    color: #111827 !important;

    font-weight: 700 !important;
}


/* =========================================================
   TABLAS - CORRELACIÓN
========================================================= */

/* Contenedor de la tabla */
div[data-testid="stDataFrame"] {
    background-color: #ffffff !important;
    border: 1px solid #dfe3e8 !important;
    border-radius: 12px !important;
    overflow: hidden !important;
}

/* Toda la tabla */
div[data-testid="stDataFrame"] div {
    color: #1f2937 !important;
}

/* Encabezados */
div[data-testid="stDataFrame"] th {
    background-color: #e9ecef !important;
    color: #1f2937 !important;
    font-weight: 700 !important;
}

/* Celdas */
div[data-testid="stDataFrame"] td {
    background-color: #ffffff !important;
    color: #1f2937 !important;
}

/* Texto dentro de las celdas */
div[data-testid="stDataFrame"] span {
    color: #1f2937 !important;
}

/* Texto generado por Glide Data Grid */
div[data-testid="stDataFrame"] [role="gridcell"] {
    color: #1f2937 !important;
}

/* Encabezados del grid */
div[data-testid="stDataFrame"] [role="columnheader"] {
    color: #1f2937 !important;
    background-color: #e9ecef !important;
}

/* Hover */
div[data-testid="stDataFrame"] [role="gridcell"]:hover {
    background-color: #f3f4f6 !important;
}

/* Si usas st.table en alguna parte */
.dataframe {
    background-color: #ffffff !important;
    color: #1f2937 !important;
}

.dataframe th {
    background-color: #e9ecef !important;
    color: #1f2937 !important;
}

.dataframe td {
    background-color: #ffffff !important;
    color: #1f2937 !important;
}


/* =========================================================
   SELECTBOX
========================================================= */

div[data-baseweb="select"] > div {

    background-color: #ffffff !important;

    border: 1px solid #cfd4da !important;

    border-radius: 10px !important;

    color: #1f2937 !important;
}

div[data-baseweb="select"] > div:hover {

    border-color: #f2b705 !important;
}


/* =========================================================
   INPUTS
========================================================= */

input,
textarea {

    background-color: #ffffff !important;

    color: #1f2937 !important;

    border: 1px solid #cfd4da !important;

    border-radius: 8px !important;
}

input:focus,
textarea:focus {

    border-color: #f2b705 !important;

    box-shadow:
        0 0 0 1px #f2b705 !important;
}


/* =========================================================
   BOTONES
========================================================= */

.stButton > button {

    background-color: #f2b705 !important;

    color: #1f2937 !important;

    border: none !important;

    border-radius: 10px !important;

    padding: 10px 24px !important;

    font-weight: 700 !important;

    transition: all 0.2s ease;
}

.stButton > button:hover {

    background-color: #e0a900 !important;

    color: #111827 !important;

    transform: translateY(-1px);

    box-shadow:
        0 5px 15px rgba(242,183,5,0.20);
}


/* =========================================================
   BOTÓN DESCARGA
========================================================= */

div.stDownloadButton > button {

    background-color: #f2b705 !important;

    color: #1f2937 !important;

    font-weight: 700 !important;

    border-radius: 10px !important;

    border: none !important;

    padding: 10px 25px !important;

    transition: all 0.2s ease;
}

div.stDownloadButton > button:hover {

    background-color: #e0a900 !important;

    box-shadow:
        0 5px 15px rgba(242,183,5,0.20);
}


/* =========================================================
   EXPANDER
========================================================= */

div[data-testid="stExpander"] {

    background-color: #ffffff !important;

    border: 1px solid #dfe3e8 !important;

    border-radius: 12px !important;

    box-shadow:
        0 3px 10px rgba(0,0,0,0.05);
}


/* =========================================================
   GRAFICA
========================================================= */

div[data-testid="stPlotlyChart"] {

    background-color: #ffffff !important;

    border: 1px solid #dfe3e8 !important;

    border-radius: 14px !important;

    padding: 8px !important;

    box-shadow:
        0 4px 15px rgba(0,0,0,0.07);
}


/* =========================================================
   ALERTAS / MENSAJES
========================================================= */

div[data-testid="stAlert"] {

    border-radius: 10px !important;

    border: 1px solid #dfe3e8 !important;
}


/* =========================================================
   SEPARADORES
========================================================= */

hr {

    border: none;

    border-top: 1px solid #d9dde3;

    margin: 28px 0;
}


/* =========================================================
   SCROLLBAR
========================================================= */

::-webkit-scrollbar {

    width: 8px;
}

::-webkit-scrollbar-track {

    background: #eef0f3;
}

::-webkit-scrollbar-thumb {

    background: #c5cbd3;

    border-radius: 10px;
}

::-webkit-scrollbar-thumb:hover {

    background: #f2b705;
}


/* =========================================================
   TEXTO GENERAL DE STREAMLIT
========================================================= */

.stMarkdown,
.stText,
label {

    color: #374151 !important;
}


/* =========================================================
   RADIO / CHECKBOX
========================================================= */

div[data-testid="stCheckbox"] label,
div[data-testid="stRadio"] label {

    color: #374151 !important;
}


/* =========================================================
   FILE NAME / ARCHIVOS CARGADOS
========================================================= */

div[data-testid="stFileUploaderFile"] {

    background-color: #f8f9fa !important;

    border: 1px solid #dfe3e8 !important;

    border-radius: 8px !important;
}

</style>
""", unsafe_allow_html=True)

# --- TÍTULO ---
st.markdown("""
<div class="app-header">
    <div class="app-title">📄 Comparativo Frontal vs Final</div>
    <div class="app-subtitle">Comparación de mediciones PIERCE entre Frontal y Final</div>
</div>
""", unsafe_allow_html=True)
 
# --- FUNCIÓN PARA PROCESAR TXT ---
def procesar_txt_a_df(archivo):
    contenido = archivo.read().decode("latin-1").splitlines()
    encabezados, mediciones = [], []
 
    for linea in contenido:
        partes = linea.strip().split("\t")
        if "JSN" in partes and "PSN" in partes:
            encabezados = partes
            continue
        if partes and partes[0].upper() not in ["NOMINAL", "USL", "LSL", "UTL", "LTL", "URL", "LRL"]:
            mediciones.append(partes)
 
    if not encabezados or not mediciones:
        return None, []
 
    filas_med = []
    for med in mediciones:
        fila = OrderedDict({
            "JSN": med[0],
            "PSN": med[1] if len(med) > 1 else "",
            "Fecha": med[2] if len(med) > 2 else "",
            "Hora": med[3] if len(med) > 3 else ""
        })
        for i, col in enumerate(encabezados[4:], start=4):
            fila[col] = med[i] if i < len(med) else ""
        filas_med.append(fila)
 
    eje_cols = encabezados[4:]
    return pd.DataFrame(filas_med), eje_cols
 

# --- MAPEO DE EJES ---
def map_axis(front_axis):

    forced_map = {
        "1000L[Y]": "1000L[Y]",
        "1000R[Y]": "1000R[Y]",
        "1100L[X]": "3125L[X]",
        "1100L[Y]": "3125L[Y]",
        "1100L[Z]": "3125L[Z]",
        "1100R[X]": "3125R[X]",
        "1100R[Y]": "3125R[Y]",
        "1100R[Z]": "3125R[Z]"
    }

    if front_axis in forced_map:
        return forced_map[front_axis]

    match = re.match(r"(1100)([LR]\[[XYZ]\])", front_axis)
    if match:
        return f"3125{match.group(2)}"

    return front_axis

# --- SUBIDA DE ARCHIVOS ---
st.subheader("📤 Archivo Frontal/Trasero")
archivo_frontal = st.file_uploader("Carga el archivo TXT Frontal de Perceptron", type=["txt"], key="frontal")
 
st.subheader("📤 Archivo Final")
archivo_final = st.file_uploader("Carga el archivo TXT Final de Perceptron", type=["txt"], key="final")
 
# --- PROCESAMIENTO ---
if archivo_frontal and archivo_final:
    df_frontal, ejes_frontal = procesar_txt_a_df(archivo_frontal)
    df_final, ejes_final = procesar_txt_a_df(archivo_final)
 
    if df_frontal is None or df_final is None:
        st.error("⚠️ Uno de los archivos no contiene mediciones reales válidas.")
    else:
        st.success("✅ Archivos procesados correctamente. Descarga combinada lista.")
 
        df_frontal["PSN"] = df_frontal["PSN"].astype(str).str.strip()
        df_final["PSN"] = df_final["PSN"].astype(str).str.strip()

        df_match = pd.DataFrame({
            "PSN": list(
                set(df_frontal["PSN"]).intersection(
                    set(df_final["PSN"])
                )
            )
        }).sort_values("PSN").reset_index(drop=True)

        psn_validos = df_match["PSN"].unique()

        df_frontal = df_frontal[df_frontal["PSN"].isin(psn_validos)].reset_index(drop=True)
        df_final = df_final[df_final["PSN"].isin(psn_validos)].reset_index(drop=True)

        # ---------------------------------
        # EXTRAER STATION Y MODEL DINÁMICO
        # ---------------------------------

        nombre_archivo = archivo_frontal.name.replace(".txt", "")

        # Quitar timestamp inicial (todo antes del primer "_")
        if "_" in nombre_archivo:
            nombre_sin_fecha = nombre_archivo.split("_", 1)[1]
        else:
            nombre_sin_fecha = nombre_archivo

        # Separar partes
        partes = nombre_sin_fecha.split("_")

        if "Front" in partes:
            idx_front = partes.index("Front")

            # Station → todo hasta "Mod"
            station_name = "_".join(partes[:idx_front+2])

            # Modelo → lo que viene después
            model_name = "_".join(partes[idx_front+2:]) if len(partes) > idx_front+2 else "UNKNOWN"
        else:
            station_name = nombre_sin_fecha
            model_name = "UNKNOWN"
        
        # ---------------------------
        # 🔥 GENERAR MAPEOS DE EJES
        # ---------------------------
        ejes_mapeados = []
        for eje in ejes_frontal:
            eje_final = map_axis(eje)
            if eje_final in ejes_final or eje_final.startswith("3125"):
                ejes_mapeados.append((eje, eje_final))

        df_axes = pd.DataFrame(ejes_mapeados, columns=["Front-Axis", "Final-Axis"])


        # ⭐⭐ AQUI AGREGAMOS TUS 8 PUNTOS A FUERZAS ⭐⭐
        forced_extra = pd.DataFrame([
            ["1100L[X]", "3125L[X]"],
            ["1100L[Y]", "3125L[Y]"],
            ["1100L[Z]", "3125L[Z]"],
            ["1100R[X]", "3125R[X]"],
            ["1100R[Y]", "3125R[Y]"],
            ["1100R[Z]", "3125R[Z]"]
        ], columns=["Front-Axis", "Final-Axis"])

        df_axes = pd.concat([df_axes, forced_extra], ignore_index=True).drop_duplicates()


        # ⭐⭐ FIN DEL BLOQUE NUEVO ⭐⭐


        final_ejes_validos = df_axes["Final-Axis"].unique()

        columnas_base = ["PSN", "JSN", "Fecha", "Hora"]

        df_final = df_final[[c for c in columnas_base if c in df_final.columns] + 
                            [e for e in final_ejes_validos if e in df_final.columns]]

        # --- FORZAR QUE LOS EJES EXTRA EXISTAN EN AMBOS DATAFRAMES ---
        for front_eje, final_eje in forced_extra.values:
            if front_eje not in df_frontal.columns:
                df_frontal[front_eje] = np.nan
            if final_eje not in df_final.columns:
                df_final[final_eje] = np.nan



        # --- Cálculo de correlaciones ---
        df_merge = pd.merge(
            df_frontal, df_final,
            on="PSN", suffixes=("_front", "_final")
        )

        correlacion_data = []

        for front_eje, final_eje in df_axes.values:

            # Intentar primero columnas sin sufijo
            col_front_1 = front_eje
            col_final_1 = final_eje

            # Intentar columnas con sufijo del merge
            col_front_2 = f"{front_eje}_front"
            col_final_2 = f"{final_eje}_final"

            # Determinar cuáles columnas existen en df_merge
            if col_front_1 in df_merge.columns and col_final_1 in df_merge.columns:
                col_front = col_front_1
                col_final = col_final_1
            elif col_front_2 in df_merge.columns and col_final_2 in df_merge.columns:
                col_front = col_front_2
                col_final = col_final_2
            else:
                # Si no existe ninguna forma, saltar eje
                continue

            tmp = df_merge[[col_front, col_final]].copy()

            tmp[col_front] = pd.to_numeric(tmp[col_front], errors="coerce")
            tmp[col_final] = pd.to_numeric(tmp[col_final], errors="coerce")

            tmp = tmp.dropna()

            if len(tmp) < 2:
                continue

            front_vals = tmp[col_front].values
            final_vals = tmp[col_final].values

            front_mean = np.mean(front_vals)
            final_mean = np.mean(final_vals)
            correlation = np.corrcoef(front_vals, final_vals)[0, 1]
            sigma6 = np.std(front_vals) * 6
            offset_calc = final_mean - front_mean

            correlacion_data.append([
                front_eje, final_eje,
                round(front_mean, 3),
                round(final_mean, 3),
                round(correlation, 3),
                round(sigma6, 3),
                round(offset_calc, 3)
            ])

 
 
        df_correlacion = pd.DataFrame(
            correlacion_data,
            columns=[
                "Front-Axis", "Final-Axis",
                "Front-Mean", "Final-Mean",
                "Correlation", "6Sigma", "Calculated-Offset"
            ]
        )
 
        def colorear_correlacion(val):
            if isinstance(val, (int, float)):
                if val >= 0.7:
                    return 'background-color: #47FF47; color: #000000; font-weight: 600;'
                elif val >= 0.69:
                    return 'background-color: #FFFD00; color: #000000; font-weight: 600;'
            return 'color: #1f2937;'
 
        def colorear_offset(val):
            if isinstance(val, (int, float)):
                if abs(val) > 1:
                    return 'background-color: #FF0000; color: #1f2937; font-weight: 600;'
                elif abs(val) > 0.5:
                    return 'background-color: #FFFD00; color: #000000; font-weight: 600;'
            return 'color: #1f2937;'
        
        df_correlacion_styled = (
            df_correlacion.style
            .apply(lambda col: col.map(colorear_correlacion) if col.name == "Correlation" else [""]*len(col), axis=0)
            .apply(lambda col: col.map(colorear_offset) if col.name == "Calculated-Offset" else [""]*len(col), axis=0)
            .set_table_styles([
                {'selector': 'th', 'props': [('background-color', '#2b2b2b'),
                                            ('color', '#1f2937'),
                                            ('font-weight', 'bold'),
                                            ('text-align', 'center'),
                                            ('padding', '8px')]},
                {'selector': 'td', 'props': [('background-color', '#1f2937'),
                                            ('color', '#1f2937'),
                                            ('text-align', 'center'),
                                            ('padding', '8px')]},
                {'selector': 'tbody tr:hover', 'props': [('background-color', '#e9ecef')]},
                {'selector': 'table', 'props': [('border-radius', '10px'),
                                            ('overflow', 'hidden'),
                                            ('border', '1px solid #444')]}
            ])
        )

        st.subheader("📈 Correlación")
        st.dataframe(df_correlacion_styled, use_container_width=True)
 
 
        buffer = io.BytesIO()
        with pd.ExcelWriter(buffer, engine="openpyxl") as writer:
            df_frontal.to_excel(writer, index=False, sheet_name="Frontal")
            df_final.to_excel(writer, index=False, sheet_name="Final")
            df_match.to_excel(writer, index=False, sheet_name="Match_PSN")
            df_axes.to_excel(writer, index=False, sheet_name="Eje-Mapping")
            df_correlacion.to_excel(writer, index=False, sheet_name="Correlacion")

        buffer.seek(0)
        wb = openpyxl.load_workbook(buffer)
        ws = wb["Correlacion"]

        for row in ws.iter_rows(min_row=2, max_row=ws.max_row, min_col=5, max_col=5):
            for cell in row:
                if cell.value is not None:
                    if cell.value >= 0.7:
                        cell.fill = PatternFill(start_color="47FF47", end_color="47FF47", fill_type="solid")
                    elif cell.value >= 0.69:
                        cell.fill = PatternFill(start_color="FFFD00", end_color="FFFD00", fill_type="solid")

        for row in ws.iter_rows(min_row=2, max_row=ws.max_row, min_col=7, max_col=7):
            for cell in row:
                if cell.value is not None:
                    if abs(cell.value) > 1:
                        cell.fill = PatternFill(start_color="FF0000", end_color="FF0000", fill_type="solid")
                    elif abs(cell.value) > 0.5:
                        cell.fill = PatternFill(start_color="FFFD00", end_color="FFFD00", fill_type="solid")

        mean_fill = PatternFill(start_color="D3D3D3", end_color="D3D3D3", fill_type="solid")
        for col in [3, 4]:
            for row in ws.iter_rows(min_row=2, max_row=ws.max_row, min_col=col, max_col=col):
                for cell in row:
                    if cell.value is not None:
                        cell.fill = mean_fill

        excel_buffer = io.BytesIO()
        wb.save(excel_buffer)
        excel_buffer.seek(0)
 
        st.download_button(
            label="📥 Descargar Excel completo coloreado",
            data=excel_buffer,
            file_name="Mediciones_Percepton_Completo_Coloreado.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )
 
        # ---------------- Preparar datos ----------------
        df_correlacion["Checkpoint"] = df_correlacion["Front-Axis"].str.extract(r"(^\d+[LR])")
        df_correlacion["Axis"] = df_correlacion["Front-Axis"].str.extract(r"\[([XYZ])\]")

        tabla_offsets = (
            df_correlacion[["Checkpoint", "Axis", "Calculated-Offset"]]
            .rename(columns={"Calculated-Offset": "OFFSET"})
        )

        tabla_offsets["OFFSET"] = tabla_offsets["OFFSET"].round(3)


        # ---------------- Tabla editable ----------------
        st.subheader("Editar OFFSET")

        tabla_editada = st.data_editor(
            tabla_offsets,
            column_config={
                "Checkpoint": st.column_config.TextColumn(disabled=True),
                "Axis": st.column_config.TextColumn(disabled=True),
                "OFFSET": st.column_config.NumberColumn(
                    format="%.3f",
                    step=0.001
                )
            },
            hide_index=True,
            use_container_width=True
        )


        # ---------------- Generar XML ----------------
        def generar_xml(tabla, station_name, model_name):

            gauge = ET.Element("GAUGE")
            station = ET.SubElement(gauge, "STATION")
            ET.SubElement(station, "NAME").text = station_name

            model = ET.SubElement(station, "MODEL")
            ET.SubElement(model, "NAME").text = model_name

            for checkpoint_name, group in tabla.groupby("Checkpoint"):

                checkpoint = ET.SubElement(model, "CHECKPOINT")
                ET.SubElement(checkpoint, "NAME").text = checkpoint_name

                for _, row in group.iterrows():

                    axis_node = ET.SubElement(checkpoint, "AXIS")
                    ET.SubElement(axis_node, "NAME").text = row["Axis"]
                    ET.SubElement(axis_node, "OFFSET").text = str(row["OFFSET"])

                axis_node = ET.SubElement(checkpoint, "AXIS")
                ET.SubElement(axis_node, "NAME").text = "Diameter"
                ET.SubElement(axis_node, "OFFSET").text = "0"

            return ET.tostring(gauge, encoding="utf-8").decode("utf-8")


        xml_data = generar_xml(
            tabla_editada,
            station_name,
            model_name
        )


        # Vista previa
        st.code(xml_data, language="xml")


        # Descargar
        st.download_button(
            "📥 Descargar XML Editado",
            xml_data,
            "Comparacion_Perceptron_Editado.xml",
            "application/xml"
        )
