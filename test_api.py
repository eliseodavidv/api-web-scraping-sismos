import requests
import json

# Posibles endpoints API
endpoints = [
    "https://ultimosismo.igp.gob.pe/api/sismos",
    "https://ultimosismo.igp.gob.pe/api/ultimo-sismo/sismos-reportados",
    "https://ultimosismo.igp.gob.pe/api/reportados",
    "https://www.igp.gob.pe/servicios/ultimo-sismo/sismos-reportados",
]

for endpoint in endpoints:
    print(f"\nProbando: {endpoint}")
    try:
        response = requests.get(endpoint, timeout=10)
        print(f"Status: {response.status_code}")
        if response.status_code == 200:
            print("¡ENCONTRADO!")
            print(response.text[:500])
    except Exception as e:
        print(f"Error: {e}")
