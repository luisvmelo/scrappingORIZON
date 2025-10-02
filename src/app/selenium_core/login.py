from selenium.webdriver.common.by import By
from selenium.common.exceptions import TimeoutException
import os
import time
from dotenv import load_dotenv
from .browser import BrowserManager

load_dotenv()

BASE_URL = os.getenv('BASE_URL')
LOGIN_PAGE = os.getenv('LOGIN_PAGE')

class LoginManager:
    def __init__(self, browser_manager):
        self.browser = browser_manager
        self.driver = browser_manager.driver

    def login(self, username, password):
        try:
            login_url = f"{BASE_URL}{LOGIN_PAGE}"
            self.driver.get(login_url)

            usuario_field = self._find_username_field()
            senha_field = self._find_password_field()

            if not usuario_field or not senha_field:
                return False

            usuario_field.send_keys(username)
            senha_field.send_keys(password)

            # procura botao de submit
            login_button = self.driver.find_element(By.CSS_SELECTOR, 'input[type="submit"], button[type="submit"]')
            login_button.click()

            return self._wait_for_login_result()

        except:
            return False

    def _find_username_field(self):
        # tenta varios seletores ate achar
        selectors = [
            (By.ID, 'usuario'),
            (By.NAME, 'usuario'),
            (By.CSS_SELECTOR, 'input[type="text"]')
        ]

        for by, value in selectors:
            try:
                element = self.browser.wait_for_element(by, value, timeout=5)
                if element and element.is_displayed():
                    return element
            except TimeoutException:
                continue
        return None

    def _find_password_field(self):
        selectors = [
            (By.ID, 'senha'),
            (By.NAME, 'senha'),
            (By.CSS_SELECTOR, 'input[type="password"]')
        ]

        for by, value in selectors:
            try:
                element = self.browser.wait_for_element(by, value, timeout=5)
                if element and element.is_displayed():
                    return element
            except TimeoutException:
                continue
        return None

    def _wait_for_login_result(self):
        time.sleep(2)  # aguarda redirect

        current_url = self.driver.current_url
        if 'AreaLogada' in current_url or 'Home' in current_url:
            return True

        # verifica cookie de autenticacao
        cookies = {cookie['name']: cookie['value'] for cookie in self.driver.get_cookies()}
        if '.ASPXAUTH' in cookies:
            return True

        return False
