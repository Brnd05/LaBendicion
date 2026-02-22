import os
from src.procesador import procesar_apuntes
from src.consultor import generar_respuesta

def iniciar_bendicion():
    # 1. Definimos la ruta del archivo
    # Cambia 'mi_clase.pdf' por el nombre real de tu archivo
    pdf_objetivo = "apuntes/La_vida_satisfactoria_de_Herbert_Simon-Entendiendo_la_sociedad.pdf" 
    
    if not os.path.exists(pdf_objetivo):
        print(f" Error: No encuentro el archivo {pdf_objetivo} en la carpeta 'apuntes'")
        return

    # 2. Procesamos (Esto crea la base de datos en /vectorstore)
    print("--- Fase 1: Procesando conocimientos ---")
    procesar_apuntes(pdf_objetivo)

    # 3. Consultamos
    print("\n--- Fase 2: Realizando consulta ---")
    pregunta = "¿Cuantas palabras hay en total?"
    try:
        # Ahora 'resultado' es directamente el texto de la respuesta
        resultado = generar_respuesta(pregunta)
        
        print("\n LA BENDICIÓN DICE:")
        print(resultado) # Sin llaves, sin diccionarios, solo el texto.
            
    except Exception as e:
        print(f" Error al consultar: {e}")

if __name__ == "__main__":
    iniciar_bendicion()