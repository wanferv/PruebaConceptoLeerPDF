import os
import PyPDF2

def leer_desde_hasta(pdf_path, titulo_inicio, titulo_fin):
    """
    Lee el texto de un PDF desde que encuentra titulo_inicio hasta titulo_fin.
    """
    texto_extraido = ""
    capturando = False

    with open(pdf_path, "rb") as archivo_pdf:
        lector_pdf = PyPDF2.PdfReader(archivo_pdf)

        for num_pagina, pagina in enumerate(lector_pdf.pages, start=1):
            texto = pagina.extract_text()
            if not texto:
                continue

            lineas = texto.splitlines()
            for linea in lineas:
                if titulo_inicio in linea:
                    capturando = True
                if capturando:
                    texto_extraido += linea + "\n"
                if titulo_fin in linea and capturando:
                    return texto_extraido  # detener cuando encuentre el fin

    return texto_extraido


def procesar_carpeta(carpeta, titulo_inicio, titulo_fin):
    """
    Procesa todos los PDFs en una carpeta.
    """
    resultados = {}
    for archivo in os.listdir(carpeta):
        if archivo.lower().endswith(".pdf"):
            ruta_pdf = os.path.join(carpeta, archivo)
            print(f"📖 Procesando: {archivo}")
            texto = leer_desde_hasta(ruta_pdf, titulo_inicio, titulo_fin)
            resultados[archivo] = texto if texto else "[No se encontró el rango]"
    return resultados


# === Ejemplo de uso ===
carpeta_pdfs = r"../files/"
titulo_inicio = "El contratista realizó las siguientes actividades:"
titulo_fin = "Recibo a Satisfacción de Servicios: N/A"

resultados = procesar_carpeta(carpeta_pdfs, titulo_inicio, titulo_fin)

# Mostrar resultados
for archivo, texto in resultados.items():
    print("\n=== Archivo:", archivo, "===")
    print(texto)
