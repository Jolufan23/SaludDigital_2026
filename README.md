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
| 6 | `6_Reportes.ipynb` | Lee los pacientes desde MongoDB y genera los cuatro reportes en `reports/` |

## Resultados

Del archivo de origen (100,000 registros) el ETL dejó **96,241 atenciones válidas**: eliminó 2,000 duplicados y 1,759 registros sin fecha válida, y rellenó los nulos de cada campo. Todas se cargaron en MongoDB (`SaludDigital_2026.pacientes`).

### Pacientes atendidos por servicio

![Pacientes atendidos por servicio](reports/pacientes_atendidos_por_servicio.png)

### Distribución por sexo

![Distribución por sexo](reports/distribución_por_sexo.png)

### Distribución de edades

![Distribución de edades](reports/distribución_de_edades.png)

### Promedio de montos por distrito

![Promedio de montos por distrito](reports/promedio_de_montos_por_distrito.png)

## Conclusiones

1. **Calidad de los datos.** Se descartó el 3.8 % de los registros (duplicados y fechas imposibles) y entre 1 % y 3 % de cada campo venía vacío o mal escrito. El centro médico debería registrar servicio, distrito y sexo con listas desplegables y exigir la fecha.
2. **Demanda.** Medicina General atiende a 1 de cada 4 pacientes (25.6 %), seguida de Pediatría (14.6 %) y Odontología (13.6 %): son los servicios que más personal y horarios necesitan.
3. **Ingresos.** Cardiología tiene el monto promedio más alto (S/ 256.53): con el 7.8 % de los pacientes genera el 14.0 % de los ingresos, casi lo mismo que Medicina General.
4. **Perfil.** El 56.6 % son mujeres y el 41.4 % hombres. La edad mediana es 38 años; el 19.8 % son niños de 0 a 14 años y el 14.3 % tiene 60 años o más.
5. **Distritos.** El monto promedio va de S/ 181.15 en San Isidro a S/ 112.19 en Comas (61 % más). Surco aporta más pacientes y más ingresos; San Juan de Lurigancho es segundo en pacientes pero de los últimos en monto promedio. Conviene diseñar planes distintos para cada grupo de distritos.

> Los datos son simulados (semilla 2026): las cifras ilustran el método, no describen a un centro médico real.

## Autor

```bash
Proyecto desarrollado aplicando conceptos de Big Data, VS Code, Python, MongoDB y Jenkins.
Jose Culqui Goyzueta
Fecha: 14.12.2026
```
