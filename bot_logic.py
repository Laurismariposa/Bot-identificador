import random
import requests

def gen_pass(pass_length):
    elements = "+-/*!&$#?=@<>"
    password = ""

    for i in range(pass_length):
        password += random.choice(elements)

    return password


def get_dog_image_url():    
    url = 'https://random.dog/woof.json'
    res = requests.get(url)
    data = res.json()
    return data['url']

def get_fox_image_url(): 
    url = 'https://randomfox.ca/floof/' # 💡 Consejo: Usar 'floof/' es mejor que '?i=70' para un resultado aleatorio
    res = requests.get(url)
    
    # 1. Comprobación del estado de la solicitud
    # Solo intentaremos leer el JSON si la respuesta fue exitosa (código 200)
    if res.status_code == 200:
        try:
            data = res.json()
            # 2. Devolver la URL de la imagen
            # Nota: La API randomfox.ca usa la clave 'image', no 'url'
            return data['image']
        
        except requests.exceptions.JSONDecodeError:
            # Maneja el caso raro donde el estado es 200 pero el contenido no es JSON
            print("Error: La API respondió 200, pero el contenido no era JSON válido.")
            return "Lo siento, hubo un error de formato en la respuesta de la API del zorro."
    else:
        # 3. Manejar errores de conexión (404, 500, etc.)
        print(f"Error: La API del zorro respondió con el código de estado {res.status_code}")
        return "Lo siento, la API del zorro no está disponible en este momento."

