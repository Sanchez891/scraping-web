import argparse
import logging
from collections import defaultdict
from parsers import parsear_html, transformar_a_lista, filtrar_empresas
from exporter import pasar_lista_excel, pasar_lista_csv

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)


def parsear_argumentos():
    parser = argparse.ArgumentParser(description="Scraping de empresas")
    parser.add_argument("--rubro", type=str, help="Filtrar por rubro (ej: --rubro 'Servicios', 'Herramienta', 'Construcción')")
    parser.add_argument("--ciudad", type=str, help="Filtrar por ciudad (ej: --ciudad 'BUENOS AIRES', 'CÓRDOBA', 'SANTA FE')")
    parser.add_argument("--por-rubro", action="store_true", help="Mostrar empresas agrupadas por rubro en pantalla")
    parser.add_argument("--por-ciudad", action="store_true", help="Mostrar empresas agrupadas por ciudad en pantalla")
    return parser.parse_args()


def mostrar_agrupado(lista, campo):
    grupos = defaultdict(list)
    for e in lista:
        valor = getattr(e, campo)
        grupos[valor].append(e)
    for grupo, empresas in sorted(grupos.items()):
        print(f"\n{'='*50}")
        print(f"  {grupo} ({len(empresas)} empresas)")
        print(f"{'='*50}")
        for e in empresas:
            print(f"  - {e.empresa} | {e.nombre} {e.apellido} | {e.gmail}")


def main():
    args = parsear_argumentos()
    try:
        filas = parsear_html()
        lista_empresas = transformar_a_lista(filas)
        lista_filtrada = filtrar_empresas(lista_empresas, args.rubro, args.ciudad)

        if not lista_filtrada:
            logger.warning("No se encontraron empresas con los filtros aplicados")
            return

        if args.por_rubro:
            mostrar_agrupado(lista_filtrada, "rubro")
        elif args.por_ciudad:
            mostrar_agrupado(lista_filtrada, "ciudad")

        pasar_lista_excel(lista_filtrada)
        pasar_lista_csv(lista_filtrada)
        logger.info(f"Exportadas {len(lista_filtrada)} empresas a Excel y CSV")
    except Exception as e:
        logger.error(f"Error durante la ejecucion: {e}")
        raise


if __name__ == "__main__":
    main()
