import time
import logging
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CareersPage(BasePage):
    """Insider Careers sayfası işlemleri."""

    OUR_LOCATIONS_TITLE = (By.XPATH, "//h3[contains(text(), 'Our Locations')]")
    LIFE_AT_INSIDER_TITLE = (By.XPATH, "//h2[contains(text(), 'Life at Insider')]")
    SEE_ALL_TEAMS_BTN = (By.XPATH, "//a[contains(text(),'See all teams')]")
    QA_IMAGE = (By.CSS_SELECTOR, "img[src*='qa.png']")  #  yeni QA görseli

    def verify_sections_visible(self):
        """Sayfadaki ana bölümleri doğrular."""
        self.scroll_into_view(self.OUR_LOCATIONS_TITLE)
        assert self.is_displayed(self.OUR_LOCATIONS_TITLE), "'Our Locations' görünmüyor!"
        self.scroll_into_view(self.LIFE_AT_INSIDER_TITLE)
        assert self.is_displayed(self.LIFE_AT_INSIDER_TITLE), "'Life at Insider' görünmüyor!"
        self.logger.info(" 'Our Locations' ve 'Life at Insider' bölümleri doğrulandı.")

    def click_see_all_teams(self):
        """'See all teams' butonuna tıklar."""
        try:
            self.scroll_into_view(self.SEE_ALL_TEAMS_BTN)
            self.click(self.SEE_ALL_TEAMS_BTN)
            self.logger.info(" 'See all teams' butonuna tıklandı.")
        except Exception as e:
            self.logger.error(f" 'See all teams' tıklanamadı: {e}")
            raise

    def click_quality_assurance(self):
        """'Quality Assurance' görseline (QA ekibi) tıklar."""
        try:
            self.logger.info(" QA görseli yüklenmesi bekleniyor...")
            self.wait_for_element(self.QA_IMAGE, timeout=15)
            self.scroll_into_view(self.QA_IMAGE)
            time.sleep(1)
            self.click_via_js(self.QA_IMAGE)
            self.logger.info(" 'Quality Assurance' takımına tıklandı.")
        except Exception as e:
            self.logger.error(f" QA görseline tıklanamadı: {e}")
            self.take_screenshot("qa_image_click_error.png")
            raise
