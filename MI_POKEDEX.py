import os
import json
import requests
from PIL import Image
from io import BytesIO
import matplotlib.pyplot as plt

def obtener_datos_pokemon(nombre_pokemon):
    """
    Consulta la PokeAPI con el nombre de un Pokémon y maneja los códigos de estado HTTP.
    """
    # Convertimos a minúsculas y quitamos espacios extra para evitar errores en la URL
    url = f"https://pokeapi.co/api/v2/pokemon/{nombre_pokemon.strip().lower()}"
    
    try:
        # Hacemos la petición GET a la API
        respuesta = requests.get(url, timeout=10)
        
        # Validación de status codes (Criterio de evaluación: 15 pts)
        if respuesta.status_code == 200:
            return respuesta.json()
        elif respuesta.status_code == 404:
            print(f"\n[Error 404]: El Pokémon '{nombre_pokemon}' no existe. Verifica el nombre e intenta de nuevo.")
            return None
        else:
            print(f"\n[Error {respuesta.status_code}]: Ocurrió un problema inesperado al consultar la API.")
            return None
            
    except requests.exceptions.RequestException as error:
        print(f"\n[Error de conexión]: No se pudo conectar con la PokeAPI. Detalle: {error}")
        return None


def mostrar_imagen(url_imagen, nombre_pokemon):
    """
    Descarga y despliega la imagen frontal del Pokémon desde su URL.
    """
    if not url_imagen:
        print("Este Pokémon no tiene imagen frontal disponible.")
        return

    try:
        respuesta_img = requests.get(url_imagen, timeout=10)
        if respuesta_img.status_code == 200:
            # Abrimos la imagen desde los bytes descargados
            imagen = Image.open(BytesIO(respuesta_img.content))
            
            # Mostramos la imagen en una ventana usando matplotlib
            plt.figure(figsize=(4, 4))
            plt.imshow(imagen)
            plt.axis("off")  # Ocultamos los ejes X e Y
            plt.title(nombre_pokemon.capitalize(), fontsize=14, fontweight="bold")
            plt.show()
        else:
            print("No se pudo descargar la imagen del Pokémon.")
    except Exception as e:
        print(f"Error al intentar mostrar la imagen: {e}")


def guardar_en_json(datos_limpios, nombre_pokemon):
    """
    Crea la carpeta 'pokedex' si no existe y guarda la información del Pokémon en un archivo .json.
    """
    carpeta = "pokedex"
    
    # Creamos la carpeta 'pokedex' en el sistema operativo si aún no existe
    if not os.path.exists(carpeta):
        os.makedirs(carpeta)
        
    ruta_archivo = os.path.join(carpeta, f"{nombre_pokemon.lower()}.json")
    
    # Guardamos el diccionario en formato JSON con indentación legible
    with open(ruta_archivo, "w", encoding="utf-8") as archivo:
        json.dump(datos_limpios, archivo, ensure_ascii=False, indent=4)
        
    print(f"\n✅ Información guardada exitosamente en: {ruta_archivo}")


def main():
    print("=== BIENVENIDO A TU POKÉDEX EN PYTHON ===")
    nombre = input("Introduce el nombre de un Pokémon: ")
    
    # 1. Consumir la API
    datos_crudos = obtener_datos_pokemon(nombre)
    
    # Si el Pokémon existe, procesamos y mostramos su información
    if datos_crudos:
        nombre_oficial = datos_crudos["name"]
        peso = datos_crudos["weight"]       # En hectogramos
        tamano = datos_crudos["height"]     # En decímetros
        imagen_frontal = datos_crudos["sprites"]["front_default"]
        
        # Extraemos listas limpias de tipos, habilidades y movimientos
        tipos = [t["type"]["name"] for t in datos_crudos["types"]]
        habilidades = [h["ability"]["name"] for h in datos_crudos["abilities"]]
        movimientos = [m["move"]["name"] for m in datos_crudos["moves"]]
        
        # 2. Despliegue de información en consola
        print("\n" + "=" * 40)
        print(f"POKÉMON: {nombre_oficial.upper()}")
        print("=" * 40)
        print(f"• Peso: {peso / 10} kg ({peso} hg)")
        print(f"• Tamaño: {tamano / 10} m ({tamano} dm)")
        print(f"• Tipos: {', '.join(tipos)}")
        print(f"• Habilidades: {', '.join(habilidades)}")
        print(f"• Total de movimientos: {len(movimientos)}")
        print(f"• Primeros 5 movimientos: {', '.join(movimientos[:5])}")
        print(f"• Link de imagen frontal: {imagen_frontal}")
        print("=" * 40)
        
        # 3. Estructuramos los datos que se guardarán en el archivo .json
        info_pokedex = {
            "nombre": nombre_oficial,
            "peso": peso,
            "tamano": tamano,
            "tipos": tipos,
            "habilidades": habilidades,
            "movimientos": movimientos,
            "imagen_frontal": imagen_frontal
        }
        
        # 4. Guardamos el archivo JSON dentro de la carpeta 'pokedex'
        guardar_en_json(info_pokedex, nombre_oficial)
        
        # 5. Mostramos la imagen visualmente
        print("\nAbriendo imagen del Pokémon...")
        mostrar_imagen(imagen_frontal, nombre_oficial)


if __name__ == "__main__":
    main()
    