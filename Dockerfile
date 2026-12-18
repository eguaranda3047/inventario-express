# Imagen base oficial de Python.
FROM python:3.11-slim

# Directorio de trabajo dentro del contenedor.
WORKDIR /app

# Instala las dependencias de la aplicación.
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copia el código fuente.
COPY src/ ./src/

# Expone el puerto de Flask.
EXPOSE 5000

# Inicia la API.
CMD ["python", "src/app.py"]
