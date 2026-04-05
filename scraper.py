import re
import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from bs4 import BeautifulSoup

class RealEstateBot:
    def __init__(self, headless=True, proxy=None):
        chrome_options = Options()
        if headless:
            chrome_options.add_argument("--headless=new")
        chrome_options.add_argument("--disable-blink-features=AutomationControlled")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("window-size=1920,1080")
        chrome_options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/116.0.0.0 Safari/537.36")
        
        if proxy:
            chrome_options.add_argument(f'--proxy-server={proxy}')
            
        self.driver = webdriver.Chrome(options=chrome_options)
        self.wait = WebDriverWait(self.driver, 15)

    def is_direct_owner_and_renovate(self, description: str, text_html: str = "") -> bool:
        doc = (description + " " + text_html).lower()
        
        # 1. Negative Filter: Is it a real estate agency?
        agency_keywords = ['inmobiliaria', 'cucicba', 'c.u.c.i.c.b.a', 'corredor responsable', 'matricula', 'comision', 'honorarios', 'remate', 'pozo']
        for keyword in agency_keywords:
            if keyword in doc:
                return False

        # 2. Positive Filter: Is it direct owner?
        owner_keywords = ['dueño directo', 'dueno directo', 'sin comision', 'sin intermediarios', 'trato directo']
        is_owner = any(kw in doc for kw in owner_keywords)
        
        # 3. Positive Filter: Needs renovation?
        renovation_keywords = ['a refaccionar', 'estado original', 'oportunidad inversor', 'a reciclar', 'ideal obra', 'para remodelar']
        needs_renovation = any(kw in doc for kw in renovation_keywords)
        
        # We only want those that are both (or very strongly owner if not explicitly said 'renovate' but cheap)
        return is_owner and needs_renovation

    def extract_contact_safe(self, url: str):
        """
        Simulates human behavior to click 'Ver teléfono' and bypasses basic protections.
        """
        try:
            self.driver.get(url)
            # Humanize interaction: random pause, smooth scroll
            time.sleep(2)
            self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight / 3);")
            time.sleep(1)
            
            # Find the contact button. (This selector varies heavily by portal).
            # Example Generic Button matching 'Ver teléfono' or 'Contactar Whatsapp'
            contact_btn = self.wait.until(EC.element_to_be_clickable((By.XPATH, "//*[contains(text(), 'teléfono') or contains(text(), 'WhatsApp')]")))
            contact_btn.click()
            
            # Retrieve phone loaded dynamically
            time.sleep(3)
            phone_element = self.driver.find_element(By.XPATH, "//*[contains(@class, 'phone') or contains(@class, 'whatsapp')]")
            return phone_element.text
            
        except Exception as e:
            print(f"[-] Could not extract contact for {url}: {e}")
            return None

    def scan_portal(self, search_url: str):
        print(f"[*] Starting scan on {search_url}")
        # Logic to iterate over paginations, extract listing URLs and then run is_direct_owner_and_renovate
        # and extract_contact_safe for those that pass.
        
        # Mock result for logic
        mock_leads = []
        return mock_leads

    def extract_first_real_image_url(self, url: str) -> str:
        """
        Captura y devuelve la URL de la primera foto real subida por el anunciante original.
        Descarta imágenes genéricas o placeholders.
        """
        try:
            self.driver.get(url)
            time.sleep(2)
            # Busca la primera imagen que parezca del listado de propiedades. El selector depende del portal.
            img_element = self.wait.until(EC.presence_of_element_located((By.XPATH, "//img[contains(@class, 'gallery') or contains(@class, 'ui-pdp-image') or contains(@class, 'flickity') or contains(@class, 'slick-active')]")))
            img_src = img_element.get_attribute("src")
            if img_src and "data:image" not in img_src and "placeholder" not in img_src.lower():
                return img_src
            return None
        except Exception as e:
            print(f"[-] Could not extract real image for {url}: {e}")
            return None

    def scan_mercadolibre(self, search_url: str):
        print(f"[*] Starting scan on MercadoLibre: {search_url}")
        # Logica especifica para ML buscando oportunidades de dueño directo
        return []

    def scan_facebook_marketplace(self, search_url: str):
        print(f"[*] Starting scan on Facebook Marketplace: {search_url}")
        # Logica especifica para FB Marketplace
        return []

    def scan_google_search(self, query: str):
        print(f"[*] Starting Google Search for PDFs/Docs: {query}")
        # Indexaciones rapidas de PDF/doc de dueño (Ej: filetype:pdf)
        return []

    def scan_whatsapp_groups(self, source_url: str):
        print(f"[*] Experimental: Scanning for WhatsApp group invite links on {source_url}")
        # Extraer enlaces de grupos de dueños directos (chat.whatsapp.com)
        return []

    def shutdown(self):
        self.driver.quit()

if __name__ == "__main__":
    bot = RealEstateBot(headless=False)
    # bot.scan_portal("https://www.zonaprop.com.ar/departamentos-venta-capital-federal-menos-60000-dolar.html")
    bot.shutdown()
