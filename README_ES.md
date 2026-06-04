# Live ASCII Video Converter

Conversor de video en tiempo real que transforma la señal de una cámara web en arte ASCII dinámico utilizando Python y OpenCV.

Desarrollado originalmente como proyecto final para **Stanford Code in Place**.

## 🚀 Características

* **Procesamiento en tiempo real:** Captura y renderizado fluido fotograma a fotograma.
* **Cuadrícula de caracteres perfectamente alineada:** Ajuste de espaciado píxel por píxel para evitar deformaciones en caracteres angostos como puntos o comas.
* **Ventana interactiva:** Cierre intuitivo mediante la tecla `q` o directamente con el botón de cerrar (`X`) de la ventana.
* **Lienzo dinámico:** La ventana gráfica ajusta automáticamente su tamaño según la resolución de la cámara web.

---

## 🛠️ Requisitos e Instalación

Para ejecutar este proyecto en tu computadora local, necesitas tener instalado **Python 3** y las dependencias requeridas.

1. Clona este repositorio o descarga el código fuente:

```bash
git clone https://github.com/camiloalegre/live-ascii-video-converter.git
cd live-ascii-video-converter
```

2. Instala las librerías necesarias utilizando el archivo de requisitos:

```bash
pip install -r requirements.txt
```

3. Ejecuta el script principal:

```bash
python Camara_ascii.py
```

## 🧰 Tecnologías Utilizadas

* Python 3
* OpenCV
* NumPy

# 🧠 Lógica del Código y Arquitectura

El programa funciona como una tubería (*pipeline*) secuencial aplicada continuamente a cada fotograma capturado por la cámara web. La lógica se divide en los siguientes componentes principales:

## 1. Mapeo de Brillo a Caracteres ASCII

El espectro de luminosidad se gestiona mediante la función `pixel_to_ascii()`. Se define una cadena de caracteres ordenada por su densidad visual, desde el carácter `@` hasta el espacio vacío `" "`:

```python
ASCII_CHARS = "@#S%?*+;:,.. "
```

La función toma el valor de gris de un píxel (0–255) y calcula proporcionalmente qué carácter representa mejor dicho nivel de brillo.

## 2. Reducción de Resolución y Conversión a Escala de Grises

Las cámaras web suelen capturar imágenes en altas resoluciones (por ejemplo, 1920×1080). Como representar millones de caracteres simultáneamente sería computacionalmente costoso, cada fotograma se redimensiona a un ancho fijo de 110 columnas conservando su relación de aspecto original (`ascii_height`).

Posteriormente, se elimina la información de color convirtiendo la imagen a escala de grises mediante:

```python
cv2.COLOR_BGR2GRAY
```

Esto genera matrices compuestas únicamente por valores de luminosidad.

## 3. Lienzo Dinámico y Solución de Espaciado

Las tipografías digitales estándar no asignan el mismo ancho visual a todos los caracteres. Por ejemplo, un punto `.` ocupa menos espacio que un símbolo `%`. Si se imprimieran líneas completas de texto sin control de espaciado, la imagen resultante se deformaría.

Para evitarlo, el programa implementa una cuadrícula rígida:

* Cada carácter ocupa una celda de 10 píxeles de ancho por 13 píxeles de alto.
* El tamaño de la ventana (`output_image`) se calcula multiplicando la cantidad de caracteres por estas dimensiones fijas.
* Mediante bucles anidados (`for`), se recorre cada píxel de la matriz de grises y se calcula su posición exacta `(X, Y)` en pantalla:

$$
x_{pos} = (j \times x_{spacing}) + 10
$$

$$
y_{pos} = (i \times y_{spacing}) + y_{spacing}
$$

* Cada carácter se dibuja individualmente mediante `cv2.putText()`, garantizando una representación visual uniforme y simétrica.

## 4. Ciclo de Vida y Liberación de Recursos

La aplicación se ejecuta dentro del siguiente bucle:

```python
while True
```

Durante cada iteración se evalúan dos condiciones seguras de salida:

1. El usuario presiona la tecla `q` mientras la ventana está seleccionada.
2. El usuario hace clic en el botón de cierre (`X`), detectado mediante la propiedad de visibilidad de OpenCV:

```python
cv2.getWindowProperty()
```

Al finalizar la ejecución, todas las ventanas de OpenCV son destruidas y la cámara web es liberada para evitar que permanezca activa en segundo plano.

# 🎨 Personalización

Si deseas experimentar con el diseño visual, puedes modificar los siguientes parámetros dentro de la función `main()`.

## Color del Texto

Modifica la tupla:

```python
font_color = (0, 255, 0)
```

utilizando el formato BGR (*Blue, Green, Red*).

Ejemplos:

```python
(255, 255, 255)  # Blanco
(0, 140, 255)    # Ámbar retro
```

## Tamaño de la Ventana

Modifica:

```python
ascii_width
```

para aumentar o disminuir la cantidad de columnas de texto que serán procesadas y mostradas en pantalla.
