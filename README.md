# Drug Screening Document Processor

Una aplicación web que utiliza PyTorch y Python para procesar imágenes de drug screening, extraer números telefónicos escritos a mano y guardar los documentos procesados.

## Características

- **Procesamiento de Imágenes**: Procesa imágenes frontales y traseras de drug screenings
- **OCR Inteligente**: Extrae números telefónicos escritos a mano usando EasyOCR
- **Interfaz Web**: Interfaz fácil de usar construida con Flask
- **Guardado Automático**: Guarda las imágenes procesadas y números telefónicos en carpetas seleccionables
- **Vista Previa**: Muestra vista previa de las imágenes antes del procesamiento

## Instalación

1. Clona o descarga este repositorio
2. Instala las dependencias:
```bash
pip install -r requirements.txt
```

## Uso

1. Ejecuta la aplicación:
```bash
python app.py
```

2. Abre tu navegador y ve a: `http://localhost:5000`

3. Sube las imágenes:
   - **Imagen Frontal**: La parte delantera del drug screening
   - **Imagen Trasera**: La parte trasera con el número telefónico escrito a mano

4. Especifica la carpeta donde quieres guardar los archivos procesados

5. Haz clic en "Procesar Imágenes"

## Estructura de Archivos de Salida

Los archivos se guardan con el siguiente formato:
- `drugscreening_front_YYYYMMDD_HHMMSS_ID.jpg` - Imagen frontal procesada
- `drugscreening_back_YYYYMMDD_HHMMSS_ID.jpg` - Imagen trasera procesada  
- `phone_number_YYYYMMDD_HHMMSS_ID.txt` - Archivo de texto con el número telefónico extraído

## Tecnologías Utilizadas

- **Flask**: Framework web
- **EasyOCR**: Reconocimiento óptico de caracteres
- **OpenCV**: Procesamiento de imágenes
- **PyTorch**: Backend de deep learning
- **PIL**: Manipulación de imágenes

## Formatos de Imagen Soportados

- PNG
- JPG/JPEG
- GIF
- BMP
- TIFF

## Configuración

La aplicación está configurada para:
- Ejecutarse en puerto 5000
- Aceptar archivos de hasta 16MB
- Procesar imágenes automáticamente

## Notas de Seguridad

- Cambia la `secret_key` en `app.py` para producción
- Los archivos temporales se eliminan automáticamente después del procesamiento
- Se validan los tipos de archivo antes del procesamiento