# Chatbot Universitario UPQ

Chatbot de preguntas frecuentes sobre la **Universidad Politécnica de Querétaro (UPQ)**. Clasifica la pregunta del usuario en una *intención* mediante aprendizaje supervisado local (scikit-learn con TF-IDF), sin servicios externos, y responde con la información oficial asociada. Incluye una interfaz web hecha con Streamlit.

## Integrantes

| Nombre | Matrícula | Rol |
|--------|-----------|-----|
| _Nombre completo_ | _Matrícula_ | _Rol (p. ej. corpus y datos)_ |
| _Nombre completo_ | _Matrícula_ | _Rol (p. ej. preprocesamiento y modelo)_ |
| _Nombre completo_ | _Matrícula_ | _Rol (p. ej. interfaz y documentación)_ |

## Flujo de funcionamiento

1. El usuario escribe una **pregunta** en la interfaz.
2. **Limpieza** del texto (minúsculas, acentos, signos de puntuación, etc.).
3. **TF-IDF**: el texto se transforma en un vector con el vectorizador entrenado.
4. **Modelo** de clasificación: predice la intención.
5. Se obtiene la **intención y la confianza** (probabilidad) de la predicción.
6. Si la confianza es **mayor o igual al umbral**, se muestra la **respuesta oficial** de esa intención; si es **menor**, se muestra un **mensaje de respaldo (fallback)** indicando que no se entendió la pregunta.

## Estructura del proyecto

```
ChatBot/
├── app.py                          # Interfaz Streamlit
├── requirements.txt                # Dependencias
├── README.md
├── .gitignore
├── data/
│   └── corpus_upq.csv              # Corpus de entrenamiento
├── models/
│   ├── modelo.pkl                  # Modelo entrenado
│   ├── vectorizador.pkl            # Vectorizador TF-IDF
│   └── respuestas.json             # Respuesta oficial por intención
├── notebooks/
│   └── entrenamiento_modelo.ipynb  # Entrenamiento y evaluación
└── src/
    ├── __init__.py                 # Permite importar src como paquete
    └── preprocesamiento.py         # Limpieza de texto
```

> `app.py`, el corpus, el notebook y `preprocesamiento.py` se irán añadiendo durante el desarrollo.

## Requisitos

- Python **3.10 a 3.12**
- Git

## Instalación

1. Clonar el repositorio:

   ```bash
   git clone <URL_DEL_REPOSITORIO>
   cd ChatBot
   ```

2. Crear el entorno virtual:

   ```bash
   python -m venv .venv
   ```

3. Activarlo:

   - **Windows PowerShell:**
     ```powershell
     .venv\Scripts\Activate.ps1
     ```
     Si PowerShell bloquea la ejecución de scripts:
     `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`
   - **Windows CMD:**
     ```cmd
     .venv\Scripts\activate.bat
     ```
   - **macOS / Linux:**
     ```bash
     source .venv/bin/activate
     ```

4. Instalar las dependencias:

   ```bash
   pip install -r requirements.txt
   ```

## Entrenamiento del modelo

1. Abrir el notebook con Jupyter:

   ```bash
   jupyter notebook notebooks/entrenamiento_modelo.ipynb
   ```

2. Ejecutar **todas las celdas** (Run All).

Al terminar se generan:

- `models/modelo.pkl`
- `models/vectorizador.pkl`
- `models/respuestas.json`

Estos archivos **se suben al repositorio** (no están en `.gitignore`), porque la entrega exige incluir el modelo entrenado.

## Interfaz Streamlit

Con el entorno virtual activo y el modelo ya entrenado:

```bash
streamlit run app.py
```

Se abrirá la aplicación en el navegador (por defecto en `http://localhost:8501`).

## Formato del corpus

Archivo `data/corpus_upq.csv`, codificado en UTF-8, con tres columnas:

| Columna | Descripción |
|---------|-------------|
| `texto` | Pregunta o variante formulada por un usuario |
| `intencion` | Etiqueta de la intención (p. ej. `inscripcion`, `becas`) |
| `respuesta` | Respuesta oficial asociada a la intención |

Meta: **10 a 15 intenciones**, con **20 o más variantes** de pregunta por cada una. Todas las filas de una misma intención comparten la misma `respuesta`.

Ejemplo:

```csv
texto,intencion,respuesta
"¿Cuándo son las inscripciones?",inscripcion,"Texto oficial de la respuesta..."
```

## Checklist de avance

- [ ] Definir las intenciones (10-15)
- [ ] Redactar respuestas oficiales verificadas
- [ ] Construir `data/corpus_upq.csv` (20+ variantes por intención)
- [ ] Implementar `src/preprocesamiento.py`
- [ ] Crear `notebooks/entrenamiento_modelo.ipynb`
- [ ] Entrenar y evaluar el modelo (métricas y matriz de confusión)
- [ ] Definir el umbral de confianza
- [ ] Generar `models/modelo.pkl`, `models/vectorizador.pkl` y `models/respuestas.json`
- [ ] Implementar `app.py` con Streamlit
- [ ] Probar el mensaje de fallback con preguntas fuera de dominio
- [ ] Completar la tabla de integrantes
- [ ] Subir el modelo entrenado al repositorio
