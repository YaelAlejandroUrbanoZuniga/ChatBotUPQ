"""
Módulo de preprocesamiento de texto para el chatbot de la UPQ.

Normaliza las preguntas antes de vectorizarlas con TF-IDF para que
variantes como "¿Cuándo son las INSCRIPCIONES?" y "cuando son las
inscripciones" se representen igual.

Nota: NO se quitan stopwords ni palabras interrogativas (dónde, cuándo,
cuánto), porque ayudan a distinguir entre intenciones.
"""

import re
import unicodedata

_MARCA_ENIE = ""  # marcador temporal para proteger la ñ


def quitar_acentos(texto: str) -> str:
    """Quita acentos y diéresis de un texto, conservando la ñ/Ñ.

    Ejemplo: "Pingüino Ñandú" -> "Pinguino Ñandu"
    """
    if not isinstance(texto, str):
        return ""
    texto = texto.replace("ñ", _MARCA_ENIE).replace("Ñ", _MARCA_ENIE.upper() + "N")
    # Descompone cada letra en base + acento (NFD) y elimina los acentos
    descompuesto = unicodedata.normalize("NFD", texto)
    sin_acentos = "".join(c for c in descompuesto if unicodedata.category(c) != "Mn")
    sin_acentos = sin_acentos.replace(_MARCA_ENIE.upper() + "N", "Ñ")
    return sin_acentos.replace(_MARCA_ENIE, "ñ")


def limpiar_texto(texto: str) -> str:
    """Limpia un texto para el modelo.

    Pasos:
    1. Convierte a minúsculas.
    2. Quita acentos y diéresis (conserva la ñ).
    3. Sustituye por espacio todo lo que no sea letra, número, ñ o espacio.
    4. Colapsa espacios repetidos y quita espacios al inicio y al final.

    Si recibe algo que no es str (por ejemplo NaN o None), devuelve "".
    """
    if not isinstance(texto, str):
        return ""
    texto = quitar_acentos(texto.lower())
    texto = re.sub(r"[^a-z0-9ñ\s]", " ", texto)
    texto = re.sub(r"\s+", " ", texto)
    return texto.strip()


if __name__ == "__main__":
    ejemplos = [
        "¿Cuándo son las INSCRIPCIONES?",
        "Hola!!! ¿dónde queda la UPQ?",
        "¿Cuánto cuesta el Año escolar?",
        "  Pingüino,   Ñandú... y   más   espacios  ",
    ]
    for ejemplo in ejemplos:
        print(f"{ejemplo!r:50} -> {limpiar_texto(ejemplo)!r}")
