from logger import logger
import json
import logging
import os
from config import LOG_LEVEL
import re

ARCHIVO_DATOS = "data.json"

def validar_texto(texto, min_len=3):
    if not texto:
        raise ValueError("El campo no puede estar vacio")
    
    if len(texto.strip()) < min_len:
        raise ValueError(f"El texto debe tener al menos {min_len} caracteres")
    
    if not texto.replace(" ", " ").isalpha():
        raise ValueError("El texto solo debe contener letras")
    
    return texto.strip()

def validar_edad(edad):
    if not edad.isdigit():
        raise ValueError("La edad debe ser numerica.")
    edad = int(edad)

    if edad < 18:
        raise ValueError("El usuario debe ser mayor de edad")
    
    if edad > 90:
        raise ValueError("Edad fuera del rango de permitido")
    
    return edad

def configurar_logging():
    os.makedirs("logs", exist_ok=True)

    logging.basicConfig(
        level=getattr(logging, LOG_LEVEL),
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s", 
        datefmt="%Y-%m-%d %H:%M:%S",
        handlers=[
            logging.FileHandler("logs/app.log", encoding="utf-8"),
            logging.StreamHandler()
        ] 
    )

def manejar_error(error, mensaje="Error inesperado"):
    logger = logging.getLogger("EROR_HANDLER")
    logger.error(f"{mensaje}: {error}", exc_info=True)

def cargar_usuarios():
    """
    cargar los usuarios desde un archivo JSON.
    """
    try:
        if not os.path.exists(ARCHIVO_DATOS):
            logger.info("Archivo de datos no existe. Se inicia lista vacia.")
            return[]
        with open(ARCHIVO_DATOS,"r", encoding="utf-8") as archivo:
            logger.info("Usuarios cargados correctamente.")
            return json.load(archivo)
    
    except json.JSONDecodeError:
        logger.error("Archivo JSON dañado.")
        return[]
    
    except Exception as e:
        logger.exception("Error inesperado al cargar usuarios.")
        return[]

def guardar_usuarios(usuarios):
    # Guardar los usuarios en un archivo JSON.
    try:
        with open(ARCHIVO_DATOS,"w", encoding="utf-8") as archivo:
            json.dump(usuarios, archivo, indent=4, ensure_ascii=False) 
            logger.info("Usuarios cargados correctamente.")

    except Exception as e:
        logger.exception("Error al guardar usuarios.")

def pausar():
    # Pausa el programa hasta que el usuario presione enter.
    input("\n Presione enter para continuar...")
    