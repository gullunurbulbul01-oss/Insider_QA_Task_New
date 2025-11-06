from selenium.webdriver.common.by import By
from pages.base_page import BasePage
import time


class HomePage(BasePage):
    """Insider ana sayfası: cookie kabulü ve menü navigasyonu içerir."""

    # --- Locators ---
    ACCEPT_COOKIES = (By.ID, "wt-cli-accept-all-btn")
    LOGO = (By.CSS_SELECTOR, "img[alt='insider_logo']")

    COMPANY_DROPDOWN = (By.ID, "navbarDropdownMenuLink") # Company dropdown locator'ı
    COMPANY_DROPDOWN_WITH_TEXT = (
        By.XPATH, "//a[@id='navbarDropdownMenuLink' and contains(text(), 'Company')]"
    )
    CAREERS_LINK = (By.XPATH, "//a[contains(text(), 'Careers')]") # Careers link locator'ı

    # --- Methods ---
    def accept_cookies(self):
        """Cookies banner'ını kabul eder."""
        try:
            if self.is_displayed(self.ACCEPT_COOKIES):
                self.click(self.ACCEPT_COOKIES)
                self.logger.info(" Cookies kabul edildi.")
        except Exception as e:
            self.logger.warning(f" Cookies butonu zaten görünmüyor veya kapalı: {e}")

    def navigate_to_careers(self):
        """Company dropdown menüsüne hover yapar ve Careers sayfasına gider."""
        try:
            self.logger.info(" Company menüsüne hover yapılıyor...")
            self.hover_over(self.COMPANY_DROPDOWN_WITH_TEXT)

            self.logger.info(" Careers linkine tıklanıyor...")
            self.click_via_js(self.CAREERS_LINK)

            self.logger.info(" Careers sayfasına yönlendirme başarılı.")
        except Exception as e:
            self.logger.error(f" Company → Careers navigasyonu başarısız: {e}")
            self.take_screenshot("navigate_careers_error.png")
            raise

    def is_homepage_opened(self):
        """Ana sayfa Insider logosu üzerinden doğrulanır."""
        try:
            return self.is_displayed(self.LOGO)
        except Exception:
            return False
