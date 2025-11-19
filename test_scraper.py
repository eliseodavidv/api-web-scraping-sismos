import requests
from bs4 import BeautifulSoup

url = "https://ultimosismo.igp.gob.pe/ultimo-sismo/sismos-reportados"
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
}

response = requests.get(url, headers=headers, timeout=15)
soup = BeautifulSoup(response.content, 'html.parser')

# Buscar todas las tablas
tablas = soup.find_all('table')
print(f"Número de tablas encontradas: {len(tablas)}")

# Mostrar estructura
if tablas:
    print("\nPrimera tabla encontrada:")
    print(tablas[0].prettify()[:1000])
else:
    print("\nNo se encontraron tablas")
    print("\nBuscando divs con clase table o similar:")
    divs = soup.find_all('div', class_=lambda x: x and 'table' in str(x).lower() if x else False)
    print(f"Divs encontrados: {len(divs)}")
    
print("\n--- HTML snippet ---")
print(str(soup)[:2000])
