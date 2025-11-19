from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from bs4 import BeautifulSoup
import time

try:
    chrome_options = Options()
    chrome_options.add_argument('--headless')
    chrome_options.add_argument('--no-sandbox')
    chrome_options.add_argument('--disable-dev-shm-usage')
    
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)
    
    print("Navegando a la pagina del IGP...")
    driver.get("https://ultimosismo.igp.gob.pe/ultimo-sismo/sismos-reportados")
    
    print("Esperando que la tabla cargue...")
    wait = WebDriverWait(driver, 20)
    wait.until(EC.presence_of_element_located((By.TAG_NAME, "table")))
    
    time.sleep(5)
    
    html = driver.page_source
    soup = BeautifulSoup(html, 'html.parser')
    tabla = soup.find('table')
    
    if tabla:
        print("\n¡Tabla encontrada!")
        tbody = tabla.find('tbody')
        filas = tbody.find_all('tr')[:10] if tbody else tabla.find_all('tr')[1:11]
        
        print(f"\nTotal de filas: {len(filas)}\n")
        print("="*80)
        
        for i, fila in enumerate(filas, 1):
            columnas = fila.find_all('td')
            if len(columnas) >= 4:
                print(f"\nSismo {i}:")
                print(f"  Reporte: {columnas[0].get_text(strip=True)}")
                print(f"  Referencia: {columnas[1].get_text(strip=True)}")
                print(f"  Fecha/Hora: {columnas[2].get_text(strip=True)}")
                print(f"  Magnitud: {columnas[3].get_text(strip=True)}")
    else:
        print("No se encontro la tabla")
    
    driver.quit()
    print("\nScript completado exitosamente")
    
except Exception as e:
    print(f"\nError: {e}")
    if 'driver' in locals():
        driver.quit()
