from PIL import Image, ImageFilter, ImageEnhance
import os

def abrir_imagen(ruta):
    try:
        imagen = Image.open(ruta)
        return imagen
    except Exception as e:
        print(f"Error al abrir la imagen: {e}")
        return None

def guardar_imagen(imagen, ruta, formato=None):
    try:
        imagen.save(ruta, format=formato)
        return True
    except Exception as e:
        print(f"Error al guardar la imagen: {e}")
        return False

def redimensionar(imagen, ancho, alto, mantener_proporcion=True):
    if mantener_proporcion:
        imagen.thumbnail((ancho, alto), Image.LANCZOS)
        return imagen
    else:
        return imagen.resize((ancho, alto), Image.LANCZOS)

def aplicar_filtro(imagen, filtro):
    filtros = {
        'blur': ImageFilter.BLUR,
        'contour': ImageFilter.CONTOUR,
        'detail': ImageFilter.DETAIL,
        'edge_enhance': ImageFilter.EDGE_ENHANCE,
        'emboss': ImageFilter.EMBOSS,
        'sharpen': ImageFilter.SHARPEN,
        'smooth': ImageFilter.SMOOTH
    }
    if filtro in filtros:
        return imagen.filter(filtros[filtro])
    else:
        return imagen

def ajustar_brillo(imagen, factor):
    enhancer = ImageEnhance.Brightness(imagen)
    return enhancer.enhance(factor)

def ajustar_contraste(imagen, factor):
    enhancer = ImageEnhance.Contrast(imagen)
    return enhancer.enhance(factor)

def rotar_imagen(imagen, angulo):
    return imagen.rotate(angulo, expand=True)

def crear_miniatura(imagen, tamaño):
    imagen = imagen.copy()
    imagen.thumbnail(tamaño)
    return imagen

directorio_salida = "imagenes_procesadas"
if not os.path.exists(directorio_salida):
    os.makedirs(directorio_salida)

ruta_imagen = "ejemplo.jpg"
imagen = abrir_imagen(ruta_imagen)

if imagen:
    mini = crear_miniatura(imagen, (200, 200))
    guardar_imagen(mini, os.path.join(directorio_salida, "miniatura.jpg"))

    for filtro in ['blur', 'contour', 'detail', 'sharpen']:
        img_filtrada = aplicar_filtro(imagen, filtro)
        guardar_imagen(img_filtrada, os.path.join(directorio_salida, f"filtro_{filtro}.jpg"))

    img_brillante = ajustar_brillo(imagen, 1.5)
    guardar_imagen(img_brillante, os.path.join(directorio_salida, "brillo.jpg"))

    img_contraste = ajustar_contraste(imagen, 0.8)
    guardar_imagen(img_contraste, os.path.join(directorio_salida, "contraste.jpg"))

    img_rotada = rotar_imagen(imagen, 45)
    guardar_imagen(img_rotada, os.path.join(directorio_salida, "rotada.jpg"))
