import logging
from selenium import webdriver
from pages.home_page import HomePage
from pages.careers_page import CareersPage
from pages.QA_page import QAPage


class TestInsiderCareerFlow:
    """Insider QA Jobs uçtan uca test senaryosu."""

    def test_insider_career_flow(self):
        driver = webdriver.Chrome()
        driver.maximize_window()

        logger = logging.getLogger(__name__)
        logger.setLevel(logging.INFO)

        try:
            logger.info("Insider QA Jobs test senaryosu başlatıldı.")

            # 1 Ana sayfa
            home_page = HomePage(driver)
            home_page.go_to("https://useinsider.com/")
            home_page.accept_cookies()
            assert home_page.is_homepage_opened(), "Ana sayfa yüklenemedi!"
            logger.info("Ana sayfa açıldı ve çerezler kabul edildi.")

            # 2 Careers sayfasına git
            home_page.navigate_to_careers()
            careers_page = CareersPage(driver)
            careers_page.verify_sections_visible()
            logger.info("Careers sayfası doğrulandı.")

            # 3 QA ekibi sayfasına git
            careers_page.click_see_all_teams()
            careers_page.click_quality_assurance()
            logger.info("QA ekibi sayfası açıldı.")

            # 4 QA Jobs sayfasına geç
            qa_page = QAPage(driver)
            qa_page.open_qa_jobs_page()
            logger.info("QA Jobs sayfası açıldı ve 'Browse Open Positions' bulundu.")

            # 5 Filtreleri uygula
            qa_page.filter_by_location("Istanbul, Turkiye")
            qa_page.filter_by_department("Quality Assurance")
            logger.info("Lokasyon ve departman filtreleri başarıyla uygulandı.")

            # 6 Pozisyonları doğrula
            jobs = driver.find_elements("xpath", "//div[@class='position-list-item-wrapper bg-light']")
            assert jobs, "Hiç iş pozisyonu listelenmedi!"
            logger.info(f"{len(jobs)} adet pozisyon bulundu.")

            for i in range(len(jobs)):
                # DOM değişebileceği için her seferinde yeniden bul
                job = driver.find_elements("xpath", "//div[@class='position-list-item-wrapper bg-light']")[i]

                title = job.find_element("xpath", ".//p[contains(@class,'position-title')]").text
                dept = job.find_element("xpath", ".//span[contains(@class,'position-department')]").text
                loc = job.find_element("xpath", ".//div[contains(@class,'position-location')]").text

                logger.info(f"Pozisyon: {title} | Departman: {dept} | Lokasyon: {loc}")
                assert "Quality Assurance" in dept, f"Departman yanlış: {dept}"
                assert "Istanbul" in loc or "Turkiye" in loc, f"Lokasyon yanlış: {loc}"

            logger.info("Tüm pozisyonlar doğru filtrelendi (QA + Istanbul).")

            # 7 İlk 'View Role' butonuna tıkla
            qa_page.hover_and_click_first_view_role()
            logger.info("'View Role' butonuna tıklandı.")

            # Yeni sekmeye geç
            driver.switch_to.window(driver.window_handles[-1])
            logger.info("Yeni sekmeye geçildi (Job detay sayfası).")

            # 8 'Apply for this job' butonunu doğrula ve tıkla
            assert qa_page.verify_and_click_apply_button(), "'Apply for this job' butonu bulunamadı!"
            logger.info("'Apply for this job' butonu başarıyla bulundu ve tıklandı.")

        finally:
            try:
                driver.quit()
                logger.info("Tarayıcı başarıyla kapatıldı.")
            except Exception as e:
                logger.warning(f"Tarayıcı kapatılamadı: {e}")
