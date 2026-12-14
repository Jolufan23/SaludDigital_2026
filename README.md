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
├── main.py                # orquestador: ejecuta las 6 fases y valida
├── Jenkinsfile            # pipeline de integración continua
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

## Ejecutar todo el flujo con `main.py`

`main.py` ejecuta los notebooks en orden (con `nbclient`, guardando sus resultados) y al final valida lo que dejó cada fase:

```powershell
python main.py              # las 6 fases y la validación
python main.py --fase 4     # solo una fase
python main.py --validar    # solo la validación
python main.py --entorno    # versiones y conexión a MongoDB
```

La validación comprueba 13 puntos: carpetas, esquema de `base.csv`, 100,000 registros con nulos y duplicados en el origen, datos limpios sin nulos ni duplicados y con tipos correctos, la misma cantidad de documentos en MongoDB y los cuatro reportes. Si algo falla, termina con código de error 1.

## Integración continua con Jenkins

El `Jenkinsfile` define un pipeline que Jenkins (servicio de Windows en `localhost:8080`) ejecuta cada vez que llega un commit nuevo a la rama `main` de GitHub (revisa el repositorio cada 2 minutos):

| Etapa | Qué hace |
|---|---|
| Entorno | Muestra las versiones de Python y librerías y prueba la conexión a MongoDB |
| Fases 1-2 | Estructura de carpetas y esquema |
| Fase 3 | Genera los 100,000 registros |
| Fase 4 | ETL |
| Fase 5 | Carga en MongoDB, en la base aparte `SaludDigital_2026_ci` |
| Fase 6 | Reportes |
| Validación | `main.py --validar`: el build falla si alguna comprobación no se cumple |

Si todo sale bien, guarda como artefactos del build los cuatro reportes y `pacientes_clean.csv`.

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

## Evidencias

### Control de versiones (`git/`)

Un commit por fase, hecho desde PowerShell en la carpeta del proyecto:

| Captura | Commit |
|---|---|
| `git/1er_commit.png` | Fase 1: estructura de carpetas del proyecto y entorno virtual |
| `git/2do_commit.png` | Fase 2: esquema de datos y archivo base.csv |
| `git/3er_commit.png` | Fase 3: generación de 100000 registros simulados de pacientes |
| `git/4to_commit.png` | Fase 4: proceso ETL y datos limpios en pacientes_clean.csv |
| `git/5to_commit.png` | Fase 5: carga de pacientes en MongoDB SaludDigital_2026 |
| `git/6to_commit.png` | Fase 6: reportes, gráficos y conclusiones |

### Integración continua (`ci/`)

| Captura | Qué muestra |
|---|---|
| `ci/job_jenkins1.png` | Tarea `SaludDigital_2026`: disparador "Consultar repositorio (SCM)", que revisa GitHub cada 2 minutos (`H/2 * * * *`) |
| `ci/job_jenkins2.png` | Pipeline desde SCM: repositorio de GitHub, credencial de solo lectura y rama `*/main` |
| `ci/job_jenkins3.png` | Página de la tarea: build #3 correcto, artefactos guardados (CSV limpio y los 4 gráficos) e historial de builds |
| `ci/job_jenkins4.png` | Etapas del build #3, todas en verde, con la salida de la validación |
| `ci/job_jenkins5.png` | Final de la consola: validación 13 de 13 y `Finished: SUCCESS` |

Los builds #1 y #2 fallaron mientras se ajustaba la configuración. El #1 falló porque el token de GitHub todavía no tenía acceso al repositorio. El #2 falló porque Jupyter no podía proteger su archivo de conexión bajo la cuenta SYSTEM con la que corre el servicio de Jenkins; se resolvió con la variable `JUPYTER_ALLOW_INSECURE_WRITES` en el `Jenkinsfile`. El build #3 se lanzó solo al detectar ese commit y pasó todas las etapas.

## Autor

```bash
Proyecto desarrollado aplicando conceptos de Big Data, VS Code, Python, MongoDB y Jenkins.
Jose Culqui Goyzueta
Fecha: 14.12.2026
```
