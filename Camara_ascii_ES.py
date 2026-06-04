import cv2
import numpy as np

# 1. Definimos la escala de caracteres ASCII (de más oscuro a más claro)
ASCII_CHARS = "@#S%?*+;:,.. "

def pixel_to_ascii(pixel_value):
    """ Mapea un valor de gris (0-255) a un carácter ASCII """
    num_chars = len(ASCII_CHARS)
    index = int((pixel_value / 255) * (num_chars - 1))
    return ASCII_CHARS[index]

def main():
    # 2. Inicializamos la captura de la cámara
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print("Error: No se pudo abrir la cámara.")
        return

    # Creamos una ventana de OpenCV con un nombre fijo
    window_name = "Proyecto Final - Arte ASCII Live"
    cv2.namedWindow(window_name)

    print("Busca la ventana gráfica que se ha abierto. Presiona 'q' o la 'X' para salir.")

    while True:
        ret, frame = cap.read()
        if not ret:
            print("Error al recibir el fotograma.")
            break

        # 3. Redimensionamos el fotograma original a una resolución baja
        ascii_width = 110
        ascii_height = int(ascii_width * (frame.shape[0] / frame.shape[1]))
        resized_frame = cv2.resize(frame, (ascii_width, ascii_height))

        # 4. Convertimos a escala de grises
        gray_frame = cv2.cvtColor(resized_frame, cv2.COLOR_BGR2GRAY)

        # 5. Forzamos una cuadrícula matemática rígida por carácter
        x_spacing = 10   # Espacio horizontal para cada carácter
        y_spacing = 13   # Espacio vertical para cada línea
        
        canvas_width = (ascii_width * x_spacing) + 10
        canvas_height = (ascii_height * y_spacing) + 10
        
        # Creamos el lienzo negro con las medidas perfectas
        output_image = np.zeros((canvas_height, canvas_width, 3), dtype=np.uint8)

        # Configuración del texto de OpenCV
        font = cv2.FONT_HERSHEY_PLAIN
        font_scale = 0.8                  
        font_color = (0, 255, 0)
        line_thickness = 1

        # 6. RECORREMOS PÍXEL POR PÍXEL Y DIBUJAMOS CARÁCTER POR CARÁCTER
        for i, row in enumerate(gray_frame):
            y_pos = (i * y_spacing) + y_spacing
            
            for j, pixel in enumerate(row):
                x_pos = (j * x_spacing) + 10
                char_to_draw = pixel_to_ascii(pixel)
                cv2.putText(output_image, char_to_draw, (x_pos, y_pos), font, font_scale, font_color, line_thickness)

        # 7. Mostramos la imagen final con el texto en la ventana independiente
        cv2.imshow(window_name, output_image)

        # 8. Condición de salida: Detecta la tecla 'q' O si el usuario cierra desde la 'X'
        # cv2.WND_PROP_VISIBLE verifica si la ventana sigue visible en el sistema operativo.
        if cv2.waitKey(1) & 0xFF == ord('q') or cv2.getWindowProperty(window_name, cv2.WND_PROP_VISIBLE) < 1:
            break

    # Liberar recursos al cerrar
    cap.release()
    cv2.destroyAllWindows()
    print("Programa finalizado correctamente.")

if __name__ == '__main__':
    main()