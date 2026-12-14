"""Orquestador del proyecto SaludDigital_2026.

Ejecuta en orden los notebooks de cada fase (carpeta scripts/) y valida los resultados.

Uso:
    python main.py              # las 6 fases y la validación
    python main.py --fase 4     # solo una fase (se puede repetir: --fase 3 --fase 4)
    python main.py --validar    # solo la validación de resultados
    python main.py --entorno    # versiones de Python y librerías, y conexión a MongoDB
"""
import argparse
import os
import sys
import time
import warnings
from pathlib import Path

import nbformat
import pandas as pd
from nbclient import NotebookClient
from nbclient.exceptions import CellExecutionError
from pymongo import MongoClient

# Aviso de pyzmq en Windows al lanzar el kernel; no afecta la ejecución
warnings.filterwarnings("ignore", message="Proactor event loop does not implement add_reader")

ROOT = Path(__file__).resolve().parent
SCRIPTS = ROOT / "scripts"
FASES = {
    1: "1_Crear_Carpetas.ipynb",
    2: "2_Crear_Estructura.ipynb",
    3: "3_Generar_Data_Turismo.ipynb",
    4: "4_Proceso_ETL.ipynb",
    5: "5_Loading_MongoDB.ipynb",
    6: "6_Reportes.ipynb",
}
REPORTES = [
    "pacientes_atendidos_por_servicio.png",
    "distribución_por_sexo.png",
    "distribución_de_edades.png",
    "promedio_de_montos_por_distrito.png",
]


def ejecutar_fase(numero):
    ruta = SCRIPTS / FASES[numero]
    inicio = time.perf_counter()
    notebook = nbformat.read(ruta, as_version=4)
    try:
        NotebookClient(notebook, timeout=900, kernel_name="python3", extra_arguments=["--log-level=ERROR"],
                       resources={"metadata": {"path": str(SCRIPTS)}}).execute()
    except CellExecutionError as error:
        print(f"[FALLA] Fase {numero}: {ruta.name}: {error.ename}: {error.evalue}", flush=True)
        sys.exit(1)
    nbformat.write(notebook, ruta)
    print(f"[OK] Fase {numero}: {ruta.name} ({time.perf_counter() - inicio:.1f} s)", flush=True)


def mostrar_entorno():
    import matplotlib
    import numpy
    import pymongo

    print("Python", sys.version.split()[0], "en", sys.executable)
    print(f"pandas {pd.__version__} | numpy {numpy.__version__} | matplotlib {matplotlib.__version__} | pymongo {pymongo.version}")
    uri = os.getenv("MONGO_URI", "mongodb://localhost:27017")
    version = MongoClient(uri, serverSelectionTimeoutMS=5000).server_info()["version"]
    print(f"MongoDB {version} en {uri} (base: {os.getenv('MONGO_DB', 'SaludDigital_2026')})", flush=True)


def validar():
    """Comprueba que cada fase dejó lo que debía. Devuelve True si todo está bien."""
    resultados = []

    def revisar(descripcion, condicion):
        resultados.append(bool(condicion))
        print(f"  [{'OK' if condicion else 'FALLA'}] {descripcion}", flush=True)

    print("Validación de resultados:")
    revisar("Carpetas del proyecto", all((ROOT / c).is_dir() for c in ["data", "database", "reports", "ci", "git", "scripts"]))

    base = pd.read_csv(ROOT / "data" / "base.csv")
    revisar("base.csv con las 8 columnas del esquema", list(base.columns) == [
        "id_paciente", "nombre", "edad", "sexo", "distrito", "servicio", "fecha_atencion", "monto"])

    crudo = pd.read_csv(ROOT / "data" / "pacientes.csv", dtype=str)
    revisar(f"pacientes.csv con 100,000 registros (tiene {len(crudo):,})", len(crudo) == 100_000)
    revisar("pacientes.csv trae nulos y duplicados para limpiar", crudo.isna().any().any() and crudo.duplicated().any())

    limpio = pd.read_csv(ROOT / "database" / "pacientes_clean.csv", dtype={"id_paciente": str})
    revisar(f"pacientes_clean.csv sin nulos ({len(limpio):,} filas)", limpio.notna().all().all())
    revisar("pacientes_clean.csv sin duplicados", not limpio.duplicated().any() and limpio["id_paciente"].is_unique)
    revisar("edad entre 0 y 110 y monto mayor que 0", limpio["edad"].between(0, 110).all() and (limpio["monto"] > 0).all())
    revisar("fechas en formato AAAA-MM-DD", limpio["fecha_atencion"].str.fullmatch(r"\d{4}-\d{2}-\d{2}").all())

    uri = os.getenv("MONGO_URI", "mongodb://localhost:27017")
    base_mongo = os.getenv("MONGO_DB", "SaludDigital_2026")
    total = MongoClient(uri, serverSelectionTimeoutMS=5000)[base_mongo]["pacientes"].count_documents({})
    revisar(f"MongoDB {base_mongo}.pacientes con los mismos registros ({total:,})", total == len(limpio))

    for nombre in REPORTES:
        ruta = ROOT / "reports" / nombre
        revisar(f"reports/{nombre}", ruta.is_file() and ruta.stat().st_size > 10_000)

    print(f"Resultado: {sum(resultados)} de {len(resultados)} comprobaciones correctas", flush=True)
    return all(resultados)


def main():
    parser = argparse.ArgumentParser(description="Flujo Big Data del proyecto SaludDigital_2026")
    parser.add_argument("--fase", type=int, choices=FASES, action="append", help="ejecutar solo esta fase")
    parser.add_argument("--validar", action="store_true", help="solo validar los resultados")
    parser.add_argument("--entorno", action="store_true", help="mostrar versiones y probar la conexión a MongoDB")
    args = parser.parse_args()

    if args.entorno:
        mostrar_entorno()
        return

    if not args.validar:
        for numero in args.fase or FASES:
            ejecutar_fase(numero)
    if args.validar or not args.fase:
        if not validar():
            sys.exit(1)


if __name__ == "__main__":
    main()
