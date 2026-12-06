# Pokédex en Python - Proyecto Módulo 4 (Ucamp)

Este proyecto consiste en una aplicación de consola desarrollada en Python que funciona como una **Pokédex**, consumiendo datos en tiempo real desde la API pública [PokeAPI](https://pokeapi.co/).

## ¿Cómo se construyó?

1. **Consumo de la API:** Se utilizó la librería `requests` para realizar peticiones HTTP `GET` al endpoint `https://pokeapi.co/api/v2/pokemon/{nombre}`.
2. **Validación de códigos de estado:** Se implementó un manejo de respuestas HTTP (`200` para éxito, `404` cuando el Pokémon no existe y manejo de excepciones de red) para evitar que el programa falle ante entradas inválidas.
3. **Procesamiento y despliegue de datos:** A partir de la respuesta en formato JSON, se extrajeron las estadísticas principales (peso, tamaño, tipos, habilidades y movimientos) y la URL del sprite frontal (`front_default`). Para mostrar la imagen en pantalla se utilizaron las librerías `Pillow` y `matplotlib`.
4. **Almacenamiento local:** Mediante los módulos nativos `os` y `json`, el programa verifica si existe la carpeta `pokedex/` (la crea si no existe) y guarda la información estructurada de cada Pokémon consultado en un archivo `<nombre_pokemon>.json`.

## Requisitos e instalación

Para ejecutar este proyecto en otra computadora, es necesario tener instalado **Python 3** y las siguientes bibliotecas externas:

* `requests` (para realizar las peticiones HTTP a la API)
* `pillow` (para procesar la imagen descargada)
* `matplotlib` (para desplegar visualmente la imagen del Pokémon)

Puedes instalar todas las dependencias ejecutando el siguiente comando en la terminal:

```bash
pip install requests pillow matplotlib
https://github.com/pokemonsupre/POKEDEX.git
