import logging
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.action_chains import ActionChains


class BasePage:
    """Tüm sayfalar için ortak ve sadeleştirilmiş base sınıf."""

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.logger = logging.getLogger(__name__)

    # Sayfa işlemleri
    def go_to(self, url):
        """Belirtilen URL'ye gider."""
        self.driver.get(url)
        self.logger.info(f"URL açıldı: {url}")

    def get_current_url(self):
        """Geçerli sayfa URL'sini döner."""
        return self.driver.current_url

    # Element işlemleri
    def find(self, locator, timeout=10):
        """Elementi bekleyip bulur."""
        try:
            return WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located(locator)
            )
        except TimeoutException:
            self.logger.error(f"Element bulunamadı: {locator}")
            raise

    def click(self, locator, timeout=10):
        """Elemente normal şekilde tıklar (görünür ve tıklanabilir olmasını bekler)."""
        try:
            element = WebDriverWait(self.driver, timeout).until(
                EC.element_to_be_clickable(locator)
            )
            element.click()
            self.logger.info(f"Tıklama başarılı: {locator}")
        except TimeoutException:
            self.logger.error(f"Tıklanacak element bulunamadı: {locator}")
            raise

    def click_via_js(self, locator):
        """JavaScript ile tıklama yapar."""
        element = self.find(locator)
        self.driver.execute_script("arguments[0].click();", element)
        self.logger.info(f"JS ile tıklama yapıldı: {locator}")

    def scroll_into_view(self, locator):
        """Belirtilen elementi görünür alana kaydırır."""
        element = self.find(locator)
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        time.sleep(0.5)

    def wait_for_element(self, locator, timeout=10):
        """Elementin DOM'da görünmesini bekler."""
        try:
            WebDriverWait(self.driver, timeout).until(EC.presence_of_element_located(locator))
            return True
        except TimeoutException:
            self.logger.warning(f"Element {timeout}s içinde bulunamadı: {locator}")
            return False

    def is_displayed(self, locator):
        """Elementin görünür olup olmadığını kontrol eder."""
        try:
            self.wait.until(EC.visibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False

    # Hover (fareyle üzerine gelme)
    def hover_over(self, locator):
        """Fare ile belirtilen elementin üzerine gelinir."""
        element = self.find(locator)
        ActionChains(self.driver).move_to_element(element).perform()
        time.sleep(0.3)

    # Yardımcılar
    def take_screenshot(self, filename="screenshot.png"):
        """Ekran görüntüsü alır."""
        self.driver.save_screenshot(filename)
        self.logger.info(f"Ekran görüntüsü alındı: {filename}")
