from selenium.webdriver.common.by import By
import time
from .browser import BrowserManager

class NavigationManager:
    def __init__(self, browser_manager):
        self.browser = browser_manager
        self.driver = browser_manager.driver

    def navigate_to_negotiations(self):
        try:
            if not self._verify_logged_in():
                return False

            time.sleep(3)  # espera carregar menu

            if self._try_menu_navigation():
                return True

            return False
        except:
            return False

    def _try_menu_navigation(self):
        # segue fluxo: Gestão OPME > Consulta e Relatórios > Negociações
        try:
            if not self._click_gestao_opme():
                return False

            if not self._click_consulta_relatorios():
                return False

            if not self._click_negociacoes_por_operadora():
                return False

            time.sleep(3)
            if self._verify_negotiations_page():
                return True

            return False
        except:
            return False

    def _click_gestao_opme(self):
        try:
            time.sleep(2)
            elements = self.driver.find_elements(By.XPATH, "//a[contains(., 'Gestão OPME')]")
            if elements:
                for element in elements:
                    if element.is_displayed():
                        element.click()
                        time.sleep(3)
                        return True
            return False
        except:
            return False

    def _click_consulta_relatorios(self):
        try:
            time.sleep(2)
            elements = self.driver.find_elements(By.XPATH, "//a[contains(., 'Consulta e Relatórios')]")
            if elements:
                for element in elements:
                    if element.is_displayed():
                        element.click()
                        time.sleep(3)
                        return True
            return False
        except:
            return False

    def _click_negociacoes_por_operadora(self):
        try:
            time.sleep(2)
            elements = self.driver.find_elements(By.XPATH, "//a[contains(text(), 'Negociações por Operadora')]")
            if elements:
                element = elements[0]
                element.click()
                time.sleep(3)
                return True
            return False
        except:
            return False

    def _verify_logged_in(self):
        try:
            current_url = self.driver.current_url
            if 'login' in current_url.lower():
                return False

            try:
                cookies = {cookie['name']: cookie['value'] for cookie in self.driver.get_cookies()}
                if '.ASPXAUTH' not in cookies and 'ASP.NET_SessionId' not in cookies:
                    return False
            except:
                pass

            return True
        except:
            return False

    def _verify_negotiations_page(self):
        try:
            time.sleep(1)

            page_source = self.driver.page_source.lower()
            current_url = self.driver.current_url.lower()

            # verifica pela URL primeiro
            url_indicators = ['negociacao', 'prestador', 'operadora']
            if any(indicator in current_url for indicator in url_indicators):
                return True

            # se nao achar na url, verifica conteudo
            content_indicators = ['negociações', 'negociacao', 'operadora', 'prestador']
            found_indicators = sum(1 for indicator in content_indicators if indicator in page_source)

            if found_indicators >= 2:
                return True

            return False
        except:
            return False
