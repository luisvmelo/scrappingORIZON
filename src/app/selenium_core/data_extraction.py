from selenium.webdriver.common.by import By
from typing import List, Dict
from .browser import BrowserManager


class DataExtractor:
    def __init__(self, browser_manager: BrowserManager):
        self.browser = browser_manager
        self.driver = browser_manager.driver

    def extract_table_data(self) -> List[Dict[str, str]]:
        try:
            data = self._extract_standard_table()
            if data:
                return data

            data = self._extract_jqgrid()
            if data:
                return data

            return []

        except Exception:
            return []

    def _extract_standard_table(self) -> List[Dict[str, str]]:
        try:
            tables = self.driver.find_elements(By.TAG_NAME, 'table')

            for table in tables:
                if not table.is_displayed():
                    continue

                rows = table.find_elements(By.TAG_NAME, 'tr')
                if len(rows) < 2:
                    continue

                headers = []
                first_row = rows[0]
                header_cells = first_row.find_elements(By.CSS_SELECTOR, 'th, td')

                for i, cell in enumerate(header_cells):
                    text = cell.get_attribute('textContent').strip()
                    headers.append(text if text else f"coluna_{i}")

                if not headers:
                    continue

                data = []
                for row in rows[1:50]:
                    cells = row.find_elements(By.TAG_NAME, 'td')
                    if not cells:
                        continue

                    row_data = {}
                    for i, cell in enumerate(cells):
                        if i < len(headers):
                            text = cell.get_attribute('textContent').strip()
                            row_data[headers[i]] = text

                    if row_data:
                        data.append(row_data)

                if data:
                    return data

            return []

        except Exception:
            return []

    def _extract_jqgrid(self) -> List[Dict[str, str]]:
        try:
            grid_rows = self.driver.find_elements(By.CSS_SELECTOR, '.jqgrow, tr.ui-row-ltr')
            if not grid_rows:
                return []

            headers = []
            try:
                header_elements = self.driver.find_elements(By.CSS_SELECTOR, '.ui-jqgrid-labels th')
                for header in header_elements:
                    text = header.get_attribute('textContent').strip()
                    if text and text != ' ':
                        headers.append(text)
            except:
                pass

            if not headers:
                first_row = grid_rows[0] if grid_rows else None
                if first_row:
                    cells = first_row.find_elements(By.TAG_NAME, 'td')
                    headers = [f"coluna_{i}" for i in range(len(cells))]

            data = []
            for row in grid_rows[:50]:
                cells = row.find_elements(By.TAG_NAME, 'td')
                row_data = {}

                for i, cell in enumerate(cells):
                    if i < len(headers):
                        text = cell.get_attribute('textContent').strip()
                        row_data[headers[i]] = text

                if row_data:
                    data.append(row_data)

            return data

        except Exception:
            return []
