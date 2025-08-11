# 🕹️ Python OpenCV Game – Ejemplos básicos de juego 2D con sprites

Este repositorio contiene varios ejemplos para aprender a crear un **juego de plataformas 2D** con **Python** y **OpenCV**.
Incluye desde scripts básicos para entender el funcionamiento inicial hasta un ejemplo más completo con animaciones de sprites y movimiento sobre un fondo.

📌 URL del repositorio: [github.com/gjfresno/Python-OpenCV-Game](https://github.com/gjfresno/Python-OpenCV-Game)

---

## 🚀 Contenido del proyecto

* **ejemplo.py** → Ejemplo más básico para comenzar desde cero.
* **ejemplo2.py** → Introduce funciones adicionales para manejar imágenes y sprites.
* **ejemplo3.py** → Ejemplo más completo con animación de un personaje corriendo.
* Imágenes de prueba (`fondo.jpg`, `DoubleDragon2.jpg`, `mario.jpg`, etc.).
* **requirements.txt** → Lista de dependencias para ejecutar los ejemplos.
* **Dockerfile** → Para ejecutar en un contenedor Docker sin instalar dependencias en tu sistema.

---

## 🎮 Características

* Uso de **sprites** para animar personajes.
* Recorte y superposición de imágenes (`crop`, `special_paste`).
* Movimiento horizontal animado del personaje sobre un fondo.
* Ejemplos listos para ser adaptados con tus propios gráficos.
* Código simple y comentado para facilitar el aprendizaje.

---

## 📦 Requisitos

Este proyecto requiere Python **3.8+** y las siguientes librerías (ver `requirements.txt`):

```
opencv-contrib-python==4.5.1.48
opencv-python==4.5.3.56
numpy==1.19.5
coloredlogs 
fastapi==0.68.0
uvicorn
pycparser==2.20
pydantic==1.8.2
PyJWT==2.1.0
python-jose[cryptography]
python-multipart
cryptography==3.4.7
moviepy
keyboard
```

---

## ⚙️ Instalación

### Opción 1 – Local

```bash
git clone https://github.com/gjfresno/Python-OpenCV-Game.git
cd Python-OpenCV-Game

python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate      # Windows

pip install -r requirements.txt
```

### Opción 2 – Docker

```bash
git clone https://github.com/gjfresno/Python-OpenCV-Game.git
cd Python-OpenCV-Game

docker build -t python-opencv-game .
docker run -it --rm python-opencv-game
```

---

## ▶️ Ejecución

Ejecutar uno de los ejemplos:

```bash
python ejemplo.py
python ejemplo2.py
python ejemplo3.py
```

**Importante:** Los scripts utilizan imágenes que ya están incluidas en el repositorio (`fondo2.jpg`, `DoubleDragon2.jpg`, etc.).

---

## 📁 Estructura

```
Python-OpenCV-Game/
│
├── ejemplo.py            # Ejemplo básico
├── ejemplo2.py           # Ejemplo intermedio
├── ejemplo3.py           # Ejemplo completo (animación de personaje)
├── DoubleDragon2.jpg     # Sprites de personaje
├── fondo2.jpg            # Fondo para animación
├── mario.jpg             # Imagen de ejemplo
├── requirements.txt      # Dependencias
├── Dockerfile            # Configuración para Docker
└── ...
```

---

## 💡 Personalización

* Cambia las coordenadas en la lista `Correr` para usar tus propios sprites.
* Modifica `special_paste` para manejar transparencia según otro color.
* Añade física, detección de colisiones o interacción con teclado usando la librería `keyboard`.
