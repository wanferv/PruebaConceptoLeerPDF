import PyPDF2

def leer_pdf_pypdf2(ruta_pdf, pagina_inicio, pagina_fin=None):
    with open(ruta_pdf, 'rb') as archivo_pdf:
        lector_pdf = PyPDF2.PdfReader(archivo_pdf)
        texto_completo = ""

        # Si no se da pagina_fin, solo se lee pagina_inicio
        if pagina_fin is None:
            pagina_fin = pagina_inicio

        # Importante: las páginas empiezan en índice 0
        for num_pagina in range(pagina_inicio - 1, pagina_fin):
            if num_pagina < len(lector_pdf.pages):
                pagina = lector_pdf.pages[num_pagina]
                texto = pagina.extract_text()
                if texto:  
                    texto_completo += texto
                else:
                    texto_completo += f"\n[La página {num_pagina+1} no tiene texto reconocible]\n"

    return texto_completo


# Ejemplo de uso
ruta_del_archivo = r"./pdf/tres_pilares.pdf"

# Leer solo la página 3
print(leer_pdf_pypdf2(ruta_del_archivo, 2))

# Leer de la página 2 a la 4
#print(leer_pdf_pypdf2(ruta_del_archivo, 2, 4))
