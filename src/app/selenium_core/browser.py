import os
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

load_dotenv()

class BrowserManager:
    def __init__(self, headless=True, timeout=30):
        self.headless = headless
        self.driver = None
        self.wait = None
        self.timeout = int(os.getenv("SELENIUM_TIMEOUT", timeout))

    def create_driver(self):
        chrome_options = Options()

        if self.headless:
            chrome_options.add_argument("--headless=new")
        else:
            chrome_options.add_experimental_option("detach", True)
            chrome_options.add_argument("--start-maximized")

        # configuracoes pra evitar deteccao
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--disable-gpu")
        chrome_options.add_argument("--disable-blink-features=AutomationControlled")
        chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
        chrome_options.add_experimental_option('useAutomationExtension', False)
        chrome_options.add_argument("--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")
        chrome_options.add_argument("--window-size=1920,1080")
        chrome_options.add_argument("--disable-extensions")
        chrome_options.add_argument('--disable-infobars')
        chrome_options.add_argument("--ignore-certificate-errors")

        service = Service(ChromeDriverManager().install())
        self.driver = webdriver.Chrome(service=service, options=chrome_options)

        # esconde que é automacao
        self.driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")

        self.wait = WebDriverWait(self.driver, self.timeout)
        return self.driver

    def wait_for_element(self, by, value, timeout=None):
        t = self.timeout if timeout is None else int(timeout)
        return WebDriverWait(self.driver, t).until(
            EC.presence_of_element_located((by, value))
        )

    def close(self):
        if self.driver:
            try:
                self.driver.quit()
            except:
                pass
            finally:
                self.driver = None
                self.wait = None
