# Proyecto Big Data – Análisis de Pacientes, MongoDB y GitHub

**Caso:** Centro Médico Bienestar 2026 · Evaluación 1 del curso *Tópicos Especiales en Inteligencia de Negocios* (Universidad Nacional de Cajamarca).

## Descripción general

El proyecto simula un caso real del sector salud: desde la creación y depuración de datos de pacientes, hasta su almacenamiento en una base de datos NoSQL (MongoDB) y su visualización analítica, con control de versiones en GitHub e integración continua con Jenkins.

## Estructura del proyecto

```bash
SaludDigital_2026/
│
├── data/                  # datos de origen
│   ├── pacientes.csv
│   └── base.csv
├── database/              # datos limpios
│   └── pacientes_clean.csv
├── reports/               # gráficos y reporte tabular
├── ci/                    # evidencias de Jenkins
├── git/                   # evidencias de los commits
├── scripts/               # un notebook por fase
│   ├── 1_Crear_Carpetas.ipynb
│   ├── 2_Crear_Estructura.ipynb
│   ├── 3_Generar_Data_Turismo.ipynb
│   ├── 4_Proceso_ETL.ipynb
│   ├── 5_Loading_MongoDB.ipynb
│   └── 6_Reportes.ipynb
├── requirements.txt       # librerías del entorno virtual
└── README.md
```

## Herramientas

Python 3.15 · pandas · NumPy · Matplotlib · MongoDB 9 (pymongo) · Visual Studio Code · Git y GitHub · Jenkins

## Preparar el entorno (Windows, PowerShell)

```powershell
py -3.15 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

En VS Code, abre la carpeta del proyecto y elige el intérprete `.venv` (ya está indicado en `.vscode/settings.json`). Cada notebook de `scripts/` se ejecuta con ese kernel.

## Fases

| Fase | Notebook | Qué hace |
|---|---|---|
| 1 | `1_Crear_Carpetas.ipynb` | Crea las carpetas del proyecto con `os` y `pathlib` |
| 2 | `2_Crear_Estructura.ipynb` | Define el esquema y genera `data/base.csv` |
| 3 | `3_Generar_Data_Turismo.ipynb` | Genera `data/pacientes.csv` con 100 000 registros simulados, con nulos, texto inconsistente, fechas en varios formatos y duplicados |
| 4 | `4_Proceso_ETL.ipynb` | Limpia los datos: duplicados, nulos, texto, fechas y tipos; guarda `database/pacientes_clean.csv` |
| 5 | `5_Loading_MongoDB.ipynb` | Crea la base `SaludDigital_2026` y la colección `pacientes` (con validación de esquema e índices) e inserta los registros limpios |

## Autor

```bash
Proyecto desarrollado aplicando conceptos de Big Data, VS Code, Python, MongoDB y Jenkins.
Jose Culqui Goyzueta
Fecha: 14.12.2026
```
