import logging
import requests
from bs4 import BeautifulSoup
from models import Empresa

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)

URL = "https://aacam.com.ar/listado-proveedores/"
HEADER = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"}

MAPPING_COLUMNAS = {
    "empresa": 0,
    "rubro": 2,
    "email": 4,
    "nombre": 5,
    "apellido": 6,
    "telefono": 9,
    "web": 11,
    "ciudad": 7,
}


def obtener_html():
    respuesta = requests.get(URL, headers=HEADER)
    if respuesta.status_code != 200:
        raise ConnectionError(f"No se pudo obtener el HTML: ERROR {respuesta.status_code}")
    return respuesta.text


def parsear_html():
    html = obtener_html()
    parseado = BeautifulSoup(html, "lxml")
    tabla = parseado.find("table", id="fv-table")
    if tabla is None:
        raise ValueError("No se encontro la tabla 'fv-table' en el HTML. La estructura de la pagina puede haber cambiado.")
    t_cuerpo = tabla.find("tbody", id="fv-tbody")
    if t_cuerpo is None:
        raise ValueError("No se encontro el tbody 'fv-tbody' en la tabla.")
    filas = t_cuerpo.find_all("tr")
    if not filas:
        raise ValueError("No se encontraron filas en la tabla de proveedores.")
    logger.info(f"Se encontraron {len(filas)} empresas")
    return filas


def transformar_a_lista(filas):
    conjunto_empresas = set()
    duplicados = 0
    for i, fila in enumerate(filas, 1):
        columnas = fila.find_all("td")
        try:
            empresa = Empresa(
                nombre_empresa=columnas[MAPPING_COLUMNAS["empresa"]].text.strip(),
                rubro=columnas[MAPPING_COLUMNAS["rubro"]].text.strip(),
                nombre=columnas[MAPPING_COLUMNAS["nombre"]].text.strip(),
                apellido=columnas[MAPPING_COLUMNAS["apellido"]].text.strip(),
                gmail=columnas[MAPPING_COLUMNAS["email"]].text.strip(),
                numero_telefonico=columnas[MAPPING_COLUMNAS["telefono"]].text.strip(),
                web=columnas[MAPPING_COLUMNAS["web"]].text.strip(),
                ciudad=columnas[MAPPING_COLUMNAS["ciudad"]].text.strip(),
            )
            if not empresa.es_valida():
                logger.warning(f"Fila {i}: datos invalidos - empresa='{empresa.empresa}', email='{empresa.gmail}'")
            if empresa in conjunto_empresas:
                duplicados += 1
                continue
            conjunto_empresas.add(empresa)
        except (IndexError, KeyError) as e:
            logger.error(f"Error procesando fila {i}: {e}. La estructura de la tabla puede haber cambiado.")
    if duplicados:
        logger.info(f"Se eliminaron {duplicados} entradas duplicadas")
    return list(conjunto_empresas)


def filtrar_empresas(lista, rubro=None, ciudad=None):
    resultado = lista
    if rubro:
        resultado = [e for e in resultado if rubro.lower() in e.rubro.lower()]
    if ciudad:
        resultado = [e for e in resultado if ciudad.lower() in e.ciudad.lower()]
    logger.info(f"Empresas despues de filtrar: {len(resultado)}")
    return resultado
