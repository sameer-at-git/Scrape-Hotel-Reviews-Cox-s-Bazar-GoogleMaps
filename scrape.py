from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import pandas as pd

options = Options()
# options.add_argument('--headless')
options.add_argument('--lang=en')
options.add_argument('--log-level=3')
options.add_experimental_option('excludeSwitches', ['enable-logging'])

service = Service("chromedriver.exe")
driver = webdriver.Chrome(service=service, options=options)

queries = ["3 star hotels in Cox's Bazar"]
hotel_data = []
hotel_reviews_data = []

for q in queries:
    driver.get(f"https://www.google.com/maps/search/{q.replace(' ', '+')}/")
    time.sleep(5)

    scroll_div = driver.execute_script("return document.querySelector('div[aria-label*=\"Results\" i]')")
    last_height = 0
    for _ in range(50):
        if scroll_div:
            driver.execute_script("arguments[0].scrollTop = arguments[0].scrollHeight;", scroll_div)
        else:
            driver.execute_script("window.scrollBy(0,1000);")
        time.sleep(1)
        new_height = driver.execute_script("return arguments[0].scrollHeight;", scroll_div) if scroll_div else 0
        if new_height == last_height:
            break
        last_height = new_height

    hotel_elements = driver.find_elements(By.CSS_SELECTOR, 'a.hfpxzc')
    hotel_urls = []
    for h in hotel_elements[:5]:
        name = h.get_attribute('aria-label')
        url = h.get_attribute('href')
        if name and url:
            hotel_urls.append({'name': name, 'url': url})

    for hotel in hotel_urls:
        driver.get(hotel['url'])
        time.sleep(5)
        try:
            hotel_name = driver.find_element(By.CSS_SELECTOR, 'h1.DUwDvf.lfPIob span.a5H0ec').text or hotel['name']
        except:
            hotel_name = hotel['name']
        try:
            rating = driver.find_element(By.CSS_SELECTOR, 'span[aria-hidden="true"]').text
        except:
            rating = "Unknown"
        try:
            phone = driver.find_element(By.CSS_SELECTOR, 'div.Io6YTe.fontBodyMedium.kR99db.fdkmkc').text
        except:
            phone = "Unknown"

        hotel_data.append({'name': hotel_name, 'rating': rating, 'phone': phone, 'url': hotel['url']})

        try:
            reviews_btn = WebDriverWait(driver, 5).until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, 'div.Gpq6kf.NlVald'))
            )
            reviews_btn.click()
            time.sleep(3)
        except:
            continue

        reviews = []
        last_review_height = 0
        for _ in range(50):
            review_divs = driver.find_elements(By.CSS_SELECTOR, 'div.MyEned')
            for r in review_divs:
                try:
                    more = r.find_element(By.CSS_SELECTOR, 'button.w8nwRe.kyuRq')
                    if more.get_attribute('aria-expanded') == 'false':
                        driver.execute_script("arguments[0].click();", more)
                        time.sleep(0.2)
                except:
                    pass
                try:
                    text = r.find_element(By.CSS_SELECTOR, 'span.wiI7pd').text
                    if text not in reviews:
                        reviews.append(text)
                except:
                    continue

            review_box = driver.find_element(By.CSS_SELECTOR, 'div.section-layout.section-scrollbox')
            driver.execute_script("arguments[0].scrollTop = arguments[0].scrollHeight;", review_box)
            time.sleep(1)
            new_height = driver.execute_script("return arguments[0].scrollHeight;", review_box)
            if new_height == last_review_height:
                break
            last_review_height = new_height

        hotel_reviews_data.append({'name': hotel_name, **{f'r{i+1}': reviews[i] if i < len(reviews) else '' for i in range(30)}})

pd.DataFrame(hotel_data).to_csv('output/hotels_details.csv', index=False)
pd.DataFrame(hotel_reviews_data).to_csv('output/hotels_reviews.csv', index=False)

driver.quit()
