import pandas as pd
import requests
from tqdm import tqdm

def verificar_link(url):
    try:
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8"
        }
        respuesta = requests.head(url, headers=headers, timeout=5, allow_redirects=True)
        return respuesta.status_code
    except requests.exceptions.RequestException:
        return "Error"

archivo_entrada = "enlaces.xlsx"
archivo_salida = "resultado_links.xlsx"
columna_url = "URL"

df = pd.read_excel(archivo_entrada)

resultados = []
for url in tqdm(df[columna_url], desc="Verificando enlaces"):
    codigo = verificar_link(str(url))
    resultados.append(codigo)

df["Status"] = resultados
df.to_excel(archivo_salida, index=False)

print(f"\n✅ Verificación completada. Resultados guardados en: {archivo_salida}")
