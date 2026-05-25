import requests
import urllib.parse

API_KEY = "Fi6ak3qo646FAjs9MnA41zTe3Oyk5Hxt"  
MAIN_API = "https://www.mapquestapi.com/directions/v2/route?"

def obtener_viaje(origen, destino):
    url = MAIN_API + urllib.parse.urlencode({"key": API_KEY, "from": origen, "to": destino})
    response = requests.get(url)
    
    if response.status_code == 200:
        json_data = response.json()
        status_code = json_data["info"]["statuscode"]
        
        if status_code == 0:
            route_data = json_data["route"]
            
            # Conversión de millas a kilómetros (1 milla = 1.60934 km)
            distancia_km = route_data["distance"] * 1.60934
            
            # Desglose del tiempo de viaje
            tiempo_segundos = route_data["time"]
            horas = tiempo_segundos // 3600
            minutos = (tiempo_segundos % 3600) // 60
            segundos = tiempo_segundos % 60
            
            # Estimación de combustible (asumiendo rendimiento de 12 km/L por ejemplo)
            combustible_litros = distancia_km / 12.0
            
            # Impresión de resultados con formato de dos decimales e indicaciones
            print("\n" + "="*50)
            print(f"NARRATIVA DEL VIAJE: {origen.title()} -> {destino.title()}")
            print("="*50)
            print(f"Distancia: {distancia_km:.2f} km")
            print(f"Duración: {int(horas)} horas, {int(minutos)} minutos y {int(segundos)} segundos")
            print(f"Combustible requerido: {combustible_litros:.2f} litros")
            print("-" * 50)
            print("Indicaciones de Ruta:")
            for leg in route_data["legs"]:
                for maneuver in leg["maneuvers"]:
                    print(f"- {maneuver['narrative']}")
            print("="*50 + "\n")
        else:
            print(f"\nError en la ruta (Código {status_code}): Verifique las ciudades ingresadas.\n")
    else:
        print("\nError de conexión con el servidor de MapQuest.\n")

# Bucle principal interactivo con opción de salida
print("=== Buscador de Rutas MapQuest ===")
print("Para cerrar el programa en cualquier momento, presione 'q'.")

while True:
    origen = input("Ciudad de Origen: ").strip()
    if origen.lower() == 'q':
        print("Saliendo del programa...")
        break
        
    destino = input("Ciudad de Destino: ").strip()
    if destino.lower() == 'q':
        print("Saliendo del programa...")
        break
        
    if origen and destino:
        obtener_viaje(origen, destino)
    else:
        print("Error: Ambas ciudades deben ser válidas.")