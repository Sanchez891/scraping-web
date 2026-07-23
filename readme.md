# Scraping Web - Proveedores

Scraping de la pagina de proveedores de AACAM (Asociacion Argentina de 
Compras y Administracion de Materiales).

## Datos extraidos

- Nombre de empresa
- Rubro
- Nombre y apellido del contacto
- Email
- Telefono
- Sitio web
- Ciudad

## Instalacion

### Linux / Mac

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### Windows

```cmd
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

> **Nota:** Si `python` no funciona, probá con `python3` o verificá que 
> Python esté instalado y agregado al PATH.

## Uso

### Ejecucion basica

```bash
python scraper.py
```

Esto descarga los datos, los exporta a Excel y CSV en la carpeta `output/`.

### Ayuda (`--help`)

Para ver todos los argumentos disponibles:

```bash
python scraper.py --help
```

Salida:
```
usage: scraper.py [-h] [--rubro RUBRO] [--ciudad CIUDAD] 
                  [--por-rubro] [--por-ciudad]

Scraping de empresas

options:
  -h, --help       show this help message and exit
  --rubro RUBRO    Filtrar por rubro (ej: --rubro 'Servicios',
                   'Herramienta', 'Construccion')
  --ciudad CIUDAD  Filtrar por ciudad (ej: --ciudad 'BUENOS AIRES',
                   'CORDOBA', 'SANTA FE')
  --por-rubro      Mostrar empresas agrupadas por rubro en pantalla
  --por-ciudad     Mostrar empresas agrupadas por ciudad en pantalla
```

### Filtros

Filtrar solo por ciudad:
```bash
python scraper.py --ciudad "BUENOS AIRES"
```

Filtrar solo por rubro:
```bash
python scraper.py --rubro "Servicios"
```

Combinar ambos filtros:
```bash
python scraper.py --rubro "Herramienta" --ciudad "SANTA FE"
```

### Agrupacion en pantalla

Mostrar empresas agrupadas por rubro:
```bash
python scraper.py --por-rubro
```

Mostrar empresas agrupadas por ciudad:
```bash
python scraper.py --por-ciudad
```

Combinar filtro con agrupacion:
```bash
python scraper.py --ciudad "BUENOS AIRES" --por-rubro
```

> **Nota:** Los filtros son case-insensitive. Ej: `--ciudad "buenos aires"` 
> funciona igual que `--ciudad "BUENOS AIRES"`.

## Salida

- `output/empresas_excel.xlsx` - Archivo Excel con los datos
- `output/empresas_csv.csv` - Archivo CSV (alternativa mas ligera)

## Estructura del proyecto

```
scraping-web/
├── scraper.py          # Orquestador principal
├── parsers.py          # Logica de scraping y parsing
├── models.py           # Modelo de datos (Empresa)
├── exporter.py         # Exportacion a Excel y CSV
├── requirements.txt    # Dependencias
├── readme.md           # Esta documentacion
└── output/             # Archivos generados
    ├── empresas_excel.xlsx
    └── empresas_csv.csv
```
