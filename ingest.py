
import requests
from datetime import date # De la librería de python me quedo únicamente con el día

hoy = date.today().isoformat() # No hace falta declarar tipos  en python y así es como obtengo la fecha de mi ordenador (Isoformat es para convertir el texto en un formato estandar)

url = (
    # Url a la que le voy a pedir los datos 
    f"https://apidatos.ree.es/es/datos/mercados/precios-mercados-tiempo-real"
    f"?start_date={hoy}T00:00&end_date={hoy}T23:59&time_trunc=hour"
)

respuesta = requests.get(url); # Envio peticicon http a esa web y guardo lo que me devuelve el servidor en la variable respuesta 
print("Estado: ", respuesta.status_code)  # Imprime por pantalla el estado de la peticion (statis_code será un campo de los datos requests.get entiendo)

datos = respuesta.json() #Convierte el texto json que manda el servidor en un diccionario pyhton con clave valor  como un Hash Map en Java
print("Claves principales:", datos.keys()) # Muestra los nombres de los cajones principales para ver lo que tiene la API 

precios = datos["included"][0]["attributes"]["values"] # Entro en el primer elmento de la clave included y luego en atributos y valores 
for fila in precios[:3]: # Bucle for que recorre los 3 primeros elementos de la lista ([:3]) -> Desde el principio hasta la posición 3 sin incluirla
    print(fila["datetime"], "->", fila["value"], "Euros/Mwh") # En cada vuelta imprimo la fecha / hora y el precio de esa fila 



