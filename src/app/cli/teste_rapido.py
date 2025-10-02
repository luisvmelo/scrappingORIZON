import os
import sys
from dotenv import load_dotenv

sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..', '..'))

ENV_PATH = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..', '.env'))
load_dotenv(dotenv_path=ENV_PATH, override=True, encoding='utf-8')

from src.app.selenium_core.browser import BrowserManager
from src.app.selenium_core.navigation import NavigationManager

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
from selenium.webdriver.common.keys import Keys
import time

USERNAME = os.getenv('ORIZON_USERNAME') or os.getenv('USERNAME')
PASSWORD = os.getenv('ORIZON_PASSWORD') or os.getenv('PASSWORD')
HEADLESS = True


def obter_filtros_usuario():
    especialidade = input("Especialidade: ").strip()
    fornecedor = input("Fornecedor: ").strip()
    return especialidade, fornecedor


def fast_login(driver, username, password):
    login_url = "https://opme.orizon.com.br/TSNMVC/Account/Login"
    driver.get(login_url)

    wait = WebDriverWait(driver, 10)

    user_field = wait.until(EC.presence_of_element_located((By.NAME, "usuario")))
    pass_field = driver.find_element(By.NAME, "senha")

    user_field.send_keys(username)
    pass_field.send_keys(password)

    submit_btn = driver.find_element(By.CSS_SELECTOR, "input[type='submit'], button[type='submit']")
    submit_btn.click()

    time.sleep(2)

    return 'login' not in driver.current_url.lower()


def selecionar_operadora(driver, nome_operadora="Bradesco"):
    try:
        time.sleep(1)

        dropdown_selectors = [
            'select',
            'select[name*="operadora" i]',
            '#codOperadora'
        ]

        dropdown_element = None
        for selector in dropdown_selectors:
            try:
                elements = driver.find_elements(By.CSS_SELECTOR, selector)
                for element in elements:
                    if element.is_displayed():
                        select_obj = Select(element)
                        options_text = [opt.text for opt in select_obj.options]

                        if any('bradesco' in opt.lower() or 'selecione' in opt.lower() for opt in options_text):
                            dropdown_element = element
                            break

                if dropdown_element:
                    break

            except Exception:
                continue

        if not dropdown_element:
            return False

        select = Select(dropdown_element)

        try:
            select.select_by_visible_text(nome_operadora)
            return True
        except:
            for option in select.options:
                if nome_operadora.lower() in option.text.lower():
                    select.select_by_visible_text(option.text)
                    return True

        return False

    except Exception:
        return False


def aplicar_filtro_coluna(driver, nome_coluna, valor_filtro):
    try:
        time.sleep(1)

        column_mapping = {
            'especialidade': 0,
            'fabricante': 1,
            'tabela': 2,
            'fornecedor': 3,
            'data inicio': 4,
            'data fim': 5
        }

        col_index = column_mapping.get(nome_coluna.lower(), -1)

        if col_index == -1:
            return False

        try:
            headers = driver.find_elements(By.CSS_SELECTOR, 'th.k-filterable')

            if len(headers) > col_index:
                header = headers[col_index]

                filter_button = header.find_element(By.CSS_SELECTOR, '.k-grid-filter, .k-filter, [class*="k-i-filter"]')

                filter_button.click()
                time.sleep(1)

                filter_inputs = driver.find_elements(By.CSS_SELECTOR, '.k-filter-menu input.k-textbox, .k-animation-container input.k-textbox')

                if not filter_inputs:
                    filter_inputs = driver.find_elements(By.CSS_SELECTOR, 'input.k-textbox[type="text"]')

                if filter_inputs:
                    for input_field in filter_inputs:
                        if input_field.is_displayed():
                            input_field.clear()
                            input_field.send_keys(valor_filtro)

                            filter_buttons = driver.find_elements(By.CSS_SELECTOR, '.k-filter-menu button.k-button')

                            for button in filter_buttons:
                                if 'Filter' in button.text or 'Filtrar' in button.text:
                                    button.click()
                                    time.sleep(1)
                                    return True

                            input_field.send_keys(Keys.ENTER)
                            time.sleep(1)
                            return True

        except Exception:
            pass

        return False

    except Exception:
        return False


def verificar_homologacao(driver):
    # verifica se fornecedor ta homologado pela coluna Data Fim
    try:
        time.sleep(1)

        rows = driver.find_elements(By.CSS_SELECTOR, 'tbody tr, .k-grid tbody tr, tr.k-master-row')

        if not rows:
            return "Nenhum registro encontrado"

        data_fim_col_index = 5  # coluna de data fim

        for row in rows:
            if not row.is_displayed():
                continue

            cells = row.find_elements(By.TAG_NAME, 'td')

            if len(cells) > data_fim_col_index:
                data_fim_cell = cells[data_fim_col_index]
                data_fim_text = data_fim_cell.text.strip()

                # se data fim tiver vazia = homologado
                if not data_fim_text or data_fim_text == '' or data_fim_text == '-':
                    return "Homologado"
                else:
                    return "Não Homologado"

        return "Nenhum registro encontrado"

    except Exception as e:
        return f"Erro ao verificar: {e}"


def main():
    browser = None

    try:
        especialidade_filtro, fornecedor_filtro = obter_filtros_usuario()

        browser = BrowserManager(headless=HEADLESS)
        driver = browser.create_driver()

        if not fast_login(driver, USERNAME, PASSWORD):
            print("ERRO: Falha no login")
            return

        nav_manager = NavigationManager(browser)

        if not nav_manager.navigate_to_negotiations():
            print("ERRO: Falha na navegacao")
            return

        selecionar_operadora(driver, "Bradesco")
        time.sleep(2)

        if especialidade_filtro:
            aplicar_filtro_coluna(driver, "Especialidade", especialidade_filtro)

        if fornecedor_filtro:
            aplicar_filtro_coluna(driver, "Fornecedor", fornecedor_filtro)

        status = verificar_homologacao(driver)
        print(f"\n{status}")

    except Exception as e:
        print(f"ERRO: {e}")

    finally:
        if browser:
            browser.close()


if __name__ == "__main__":
    main()
