# Inventario Express

Aplicación de ejemplo para una práctica de CI/CD con Jenkins, Python, Flask y Docker.

## Requisitos
- Python 3.11 o compatible.
- Git.
- Docker Desktop en ejecución.
- Jenkins instalado localmente (agente/nodo Windows con Python y Docker disponibles en PATH).

## Estructura
```text
inventario-express/
├── src/
│   ├── __init__.py
│   └── app.py
├── tests/
│   └── test_app.py
├── Dockerfile
├── .dockerignore
├── Jenkinsfile
├── requirements.txt
└── README.md
```

## Ejecutar localmente
En PowerShell, desde la carpeta del proyecto:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python src/app.py
```

Abrir:
- http://127.0.0.1:5000/
- http://127.0.0.1:5000/health
- http://127.0.0.1:5000/products

## Construir y ejecutar Docker
Con Docker Desktop iniciado:

```powershell
docker build -t inventario-express:1.0 .
docker run --rm -p 5000:5000 inventario-express:1.0
```

Consultar `http://127.0.0.1:5000/health`.

## Configurar Jenkins
1. Instalar Jenkins en Windows y crear un elemento de tipo **Pipeline**.
2. En la configuración del Pipeline, seleccionar **Pipeline script from SCM** si el proyecto está en Git, o **Pipeline script** y pegar el contenido de `Jenkinsfile`.
3. Si se usa SCM, indicar la URL del repositorio y la rama `main`.
4. Asegurarse de que `python` y `docker` funcionen en la misma cuenta/servicio que ejecuta el agente Jenkins.
5. Guardar y seleccionar **Build Now**.

El Jenkinsfile está escrito para un agente Windows porque utiliza comandos `bat`. Si se ejecuta en Linux, deben cambiarse los pasos `bat` por `sh` y adaptar los comandos de copia/directorios.

## Etapas del pipeline
1. Validación del código: comprueba versión de Python y sintaxis.
2. Instalación: instala Flask.
3. Pruebas: ejecuta tres pruebas automatizadas.
4. Construcción: compila el código y prepara `dist`.
5. Docker: construye `inventario-express:1.0`.
6. Despliegue simulado: genera `deployment.txt` y lo guarda como artefacto de Jenkins.

**Importante:** el despliegue de esta práctica es simulado. La imagen se construye localmente, pero no se publica en un servidor externo.

## Repositorio Git
```powershell
git init
git add .
git commit -m "Proyecto inicial Inventario Express con pipeline CI/CD"
git branch -M main
git remote add origin URL_DE_TU_REPOSITORIO
git push -u origin main
```

## Evidencias que debes capturar
- Aplicación en `http://127.0.0.1:5000/health`.
- Respuesta de `/products`.
- Consola con las tres pruebas aprobadas.
- Imagen mostrada con `docker images`.
- Ejecución de Jenkins con todas las etapas en verde.
- Artefacto `deployment.txt` generado por el pipeline.

No se deben inventar capturas: deben obtenerse al ejecutar el proyecto en tu computadora.
