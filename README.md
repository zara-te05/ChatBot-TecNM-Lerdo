# 🎓 ChatBot TecNM Lerdo

Asistente virtual para el Instituto Tecnológico Superior de Lerdo (TecNM Campus Lerdo), desarrollado con Python, ChatterBot y spaCy.

---

## 📋 Requisitos

- Python 3.10 o superior
- pip

---

## ⚙️ Instalación

### 1. Clonar el repositorio

```bash
git clone https://github.com/tu-usuario/ChatBot-TecNM-Lerdo.git
cd ChatBot-TecNM-Lerdo
```

### 2. Crear y activar entorno virtual

```bash
python3 -m venv venv
source venv/bin/activate        # Linux / macOS
venv\Scripts\activate           # Windows
```

### 3. Instalar dependencias

```bash
pip install chatterbot chatterbot-corpus spacy
```

### 4. Descargar el modelo de español de spaCy

```bash
python -m spacy download es_core_news_md
```

---

## ▶️ Uso

```bash
python3 chatbot_tecnm.py
```

Al iniciarse, el bot cargará el modelo de lenguaje, completará el entrenamiento y mostrará el menú principal.

---

## 🗂️ Estructura del proyecto

```
ChatBot-TecNM-Lerdo/
├── chatbot_tecnm.py   # Código principal del bot
├── README.md          # Este archivo
└── venv/              # Entorno virtual (no se sube a git)
```

---

## 🧭 Flujo de navegación

```
Menú Principal
├── 1. Carreras disponibles
│   ├── Lista general de carreras
│   └── Submenú por carrera
│       ├── Descripción de la carrera
│       └── Opción para ver plan de estudios
├── 2. Proceso de admisión
├── 3. Costos y becas
├── 4. Ubicación y contacto
├── 5. Fechas importantes
├── 6. Pregunta libre (texto abierto)
└── 0. Salir
```

---

## 🧠 Cómo funciona el entrenamiento

El bot usa `ListTrainer` de ChatterBot. Cada bloque de entrenamiento es una lista donde los elementos se alternan entre pregunta y respuesta. Los bloques están separados por tema para evitar que el bot aprenda conexiones incorrectas entre temas distintos.

```python
trainer.train([
    "¿Qué carreras ofrecen?",
    "Ofrecemos las siguientes carreras: ...",
])

trainer.train([
    "¿Dónde están ubicados?",
    "Estamos en Lerdo, Durango...",
])
```

> ⚠️ **Importante:** usar `trainer.train([...])` con paréntesis, no `trainer.train = [...]`.

---

## ➕ Cómo agregar una nueva carrera

1. Agregar la carrera al diccionario `carreras_opciones`:

```python
carreras_opciones = {
    ...
    "9": "Háblame de Ingeniería Civil",
}
```

2. Agregar la opción al submenú en `mostrar_submenu_carreras()`:

```python
print("  9. 🏗️  Ing. Civil")
```

3. Agregar el entrenamiento correspondiente:

```python
trainer.train([
    "Háblame de Ingeniería Civil",
    "Descripción de la carrera...",
])
trainer.train([
    "¿Cuál es el plan de estudios de Ing. Civil?",
    "Puedes consultar el plan en: https://...",
])
```

---

## 🛠️ Tecnologías utilizadas

| Tecnología | Uso |
|---|---|
| Python 3 | Lenguaje principal |
| ChatterBot | Motor del chatbot |
| spaCy `es_core_news_md` | Procesamiento de lenguaje natural en español |

---

## 📌 Notas

- La base de datos del bot se guarda automáticamente en `db.sqlite3` en la misma carpeta del proyecto.
- Si quieres resetear el entrenamiento, elimina el archivo `db.sqlite3` y vuelve a ejecutar el script.
- Los links incluidos en las respuestas deben actualizarse con las URLs reales del TecNM Lerdo.
