import logging
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage


class QAPage(BasePage):
    """Quality Assurance (QA Jobs) sayfasındaki işlemler."""

    # --- Locators ---
    SEE_ALL_QA_JOBS_BTN = (By.CSS_SELECTOR, "a[href*='department=qualityassurance']")
    ALL_OPEN_POSITIONS_HEADER = (By.XPATH, "//h3[contains(text(), 'All open positions')]")
    BROWSE_OPEN_POSITIONS_HEADER = (By.XPATH, "//h3[contains(., 'Browse') and contains(., 'Open Positions')]")
    QUALITY_ASSURANCE_DEPARTMENT_LABEL = (
        By.XPATH, "//span[@id='select2-filter-by-department-container' and contains(text(), 'Quality Assurance')]"
    )

    # --- Filters ---
    LOCATION_DROPDOWN_ARROW = (By.XPATH, "//label[text()='Filter by Location']/following::span[@class='select2-selection__arrow'][1]")
    ISTANBUL_TURKEY_OPTION = (By.XPATH, "//li[contains(@class,'select2-results__option') and text()='Istanbul, Turkiye']")
    DEPARTMENT_DROPDOWN_ARROW = (By.XPATH, "//label[text()='Filter by Department']/following::span[@class='select2-selection__arrow'][1]")

    # --- Job elements ---
    VIEW_ROLE_BTN = (By.XPATH, "//a[contains(text(), 'View Role')]")
    APPLY_FOR_JOB_BTN = (By.XPATH, "//a[contains(text(), 'Apply for this job')]")

    # SAYFAYA GEÇİŞ
    def open_qa_jobs_page(self):
        """'See all QA jobs' butonuna tıkla ve sayfayı hafifçe yükle."""
        try:
            self.logger.info("'See all QA jobs' butonuna tıklanıyor...")
            self.wait_for_element(self.SEE_ALL_QA_JOBS_BTN)
            self.scroll_into_view(self.SEE_ALL_QA_JOBS_BTN)
            self.click_via_js(self.SEE_ALL_QA_JOBS_BTN)

            self.wait.until(EC.url_contains("open-positions"))
            self.wait.until(EC.visibility_of_element_located(self.ALL_OPEN_POSITIONS_HEADER))
            self.logger.info("'All open positions' başlığı bulundu.")

            # Sadece "Browse Open Positions" görünene kadar scroll et
            for _ in range(8):
                if self.is_displayed(self.BROWSE_OPEN_POSITIONS_HEADER):
                    self.scroll_into_view(self.BROWSE_OPEN_POSITIONS_HEADER)
                    self.logger.info("'Browse Open Positions' görünür hale getirildi.")
                    break
                self.driver.execute_script("window.scrollBy(0, 250);")


        except Exception as e:
            self.logger.error(f"QA Jobs sayfasına geçiş başarısız: {e}")
            self.take_screenshot("open_qa_jobs_page_error.png")
            raise

    # LOKASYON FİLTRESİ
    def filter_by_location(self, location="Istanbul, Turkiye"):
        """Sayfa yüklendikten sonra lokasyon seçimini yapar."""
        try:
            self.wait.until(EC.visibility_of_element_located(self.QUALITY_ASSURANCE_DEPARTMENT_LABEL))
            self.logger.info("Sayfa tamamen yüklendi, lokasyon filtresi başlatılıyor...")

            self.scroll_into_view(self.LOCATION_DROPDOWN_ARROW)
            dropdown = self.wait.until(EC.element_to_be_clickable(self.LOCATION_DROPDOWN_ARROW))
            dropdown.click()

            option = self.wait.until(EC.element_to_be_clickable(self.ISTANBUL_TURKEY_OPTION))
            option.click()
            self.logger.info(f"'{location}' seçildi.")


        except Exception as e:
            self.logger.error(f"Lokasyon filtresi başarısız: {e}")
            self.take_screenshot("filter_location_error.png")
            raise

    # DEPARTMAN FİLTRESİ
    def filter_by_department(self, department="Quality Assurance"):
        """Filter by Department menüsünden departman seçer."""
        try:
            self.logger.info(f"Departman filtresi açılıyor ({department})...")

            self.wait.until(EC.element_to_be_clickable(self.DEPARTMENT_DROPDOWN_ARROW))
            self.scroll_into_view(self.DEPARTMENT_DROPDOWN_ARROW)
            dropdown = self.wait.until(EC.element_to_be_clickable(self.DEPARTMENT_DROPDOWN_ARROW))
            dropdown.click()

            option = (By.XPATH, f"//li[contains(@class,'select2-results__option') and text()='{department}']")
            element = self.wait.until(EC.element_to_be_clickable(option))
            element.click()

            self.logger.info(f"'{department}' departmanı seçildi.")
            time.sleep(1)

        except Exception as e:
            self.logger.error(f"Departman filtresi başarısız: {e}")
            self.take_screenshot("filter_department_error.png")
            raise

    # JOB DETAYLARI
    def hover_and_click_first_view_role(self):
        """İlk 'View Role' butonuna tıklar."""
        try:
            self.wait_for_element(self.VIEW_ROLE_BTN, timeout=15)
            self.scroll_into_view(self.VIEW_ROLE_BTN)
            self.click_via_js(self.VIEW_ROLE_BTN)
            self.logger.info("'View Role' butonuna tıklandı.")
        except Exception as e:
            self.logger.error(f"'View Role' tıklanamadı: {e}")
            self.take_screenshot("view_role_error.png")
            raise

    def verify_and_click_apply_button(self):
        """'Apply for this job' butonunu doğrular ve tıklar."""
        try:
            self.logger.info("'Apply for this job' butonu aranıyor...")
            for _ in range(10):
                if self.is_displayed(self.APPLY_FOR_JOB_BTN):
                    self.scroll_into_view(self.APPLY_FOR_JOB_BTN)
                    self.click_via_js(self.APPLY_FOR_JOB_BTN)
                    self.logger.info("'Apply for this job' butonuna başarıyla tıklandı.")
                    return True
                self.driver.execute_script("window.scrollBy(0, 200);")

            self.logger.warning("'Apply for this job' butonu bulunamadı.")
            return False
        except Exception as e:
            self.logger.error(f"'Apply for this job' butonu tıklanamadı: {e}")
            self.take_screenshot("apply_button_error.png")
            return False

