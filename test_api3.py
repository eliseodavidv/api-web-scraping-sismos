import requests
import json

urls = [
    "https://ultimosismo.igp.gob.pe/ultimo-sismo/api/sismos-reportados",
    "https://ultimosismo.igp.gob.pe/ultimo-sismo/2025",
    "https://ultimosismo.igp.gob.pe/api/2025",
]

headers = {
    'User-Agent': 'Mozilla/5.0',
    'Accept': 'application/json'
}

for url in urls:
    print(f"\n{'='*60}")
    print(f"Probando: {url}")
    print('='*60)
    try:
        r = requests.get(url, headers=headers, timeout=10)
        print(f"Status: {r.status_code}")
        if r.status_code == 200:
            print("CONTENIDO:")
            print(r.text[:800])
    except Exception as e:
        print(f"Error: {e}")
