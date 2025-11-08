from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
import time
import pandas as pd
import os

options=Options()
options.add_argument('--window-size=1920,1080')
options.add_experimental_option('excludeSwitches',['enable-logging'])

service=Service("chromedriver.exe")
driver=webdriver.Chrome(service=service,options=options)

queries=["5 star hotels in Cox's Bazar"]
hotel_data=[]
hotel_reviews_data=[]

existing_names=set()
if os.path.exists('hotels_details.csv'):
    df_exist=pd.read_csv('hotels_details.csv')
    existing_names=set(df_exist['name'].tolist())

for q in queries:
    driver.get(f"https://www.google.com/maps/search/{q.replace(' ','+')}/")
    time.sleep(5)

    for _ in range(15):
        driver.execute_script("""
        var sidebar=document.querySelector('div[role=\"main\"]');
        if(sidebar)sidebar.scrollBy(0,2000);
    """)
    time.sleep(2)
    new_height=driver.execute_script("return document.querySelector('div[role=\"main\"]').scrollHeight")
    current_height=driver.execute_script("return document.querySelector('div[role=\"main\"]').scrollTop")
    if current_height+2000>=new_height:break

    hotel_elements=driver.find_elements(By.CSS_SELECTOR,'a.hfpxzc')
    print(f"Found {len(hotel_elements)} hotels")
    
    for h in hotel_elements[:20]:
        name=h.get_attribute('aria-label')
        url=h.get_attribute('href')
        if name and url:
            driver.execute_script("window.open(arguments[0]);",url)
            driver.switch_to.window(driver.window_handles[1])
            time.sleep(4)

            try:hotel_name=driver.find_element(By.CSS_SELECTOR,'h1.DUwDvf').text
            except:hotel_name=name

            if hotel_name in existing_names:
                driver.close()
                driver.switch_to.window(driver.window_handles[0])
                continue

            existing_names.add(hotel_name)
            try:rating=driver.find_element(By.CSS_SELECTOR,'div.F7nice span[aria-hidden="true"]').text
            except:rating="Unknown"
            try:phone=driver.find_element(By.XPATH,'//button[contains(@data-item-id,"phone")]').get_attribute('aria-label')
            except:phone="Unknown"

            hotel_data.append({'name':hotel_name,'rating':rating,'phone':phone,'url':url})

            try:
                reviews_btn=driver.find_element(By.XPATH,'//button[contains(.,"পর্যালোচনা")]')
                driver.execute_script("arguments[0].click();",reviews_btn)
                time.sleep(3)
            except:pass

            reviews=[]
            for _ in range(10):
                review_divs=driver.find_elements(By.CSS_SELECTOR,'div.jftiEf')
                for r in review_divs:
                    try:
                        more_btn=r.find_element(By.CSS_SELECTOR,'button.w8nwRe.kyuRq')
                        driver.execute_script("arguments[0].click();",more_btn)
                        time.sleep(0.2)
                    except:pass
                    try:
                        text=r.find_element(By.CSS_SELECTOR,'span.wiI7pd').text
                        if text and text not in reviews:reviews.append(text)
                    except:continue

                try:
                    scroll_box=driver.find_element(By.CSS_SELECTOR,'div.m6QErb.DxyBCb.kA9KIf.dS8AEf')
                    driver.execute_script("arguments[0].scrollTop=arguments[0].scrollHeight",scroll_box)
                    time.sleep(2)
                except:break
                
                if len(reviews)>=20:break

            hotel_reviews_data.append({'name':hotel_name,'reviews':reviews[:20]})
            driver.close()
            driver.switch_to.window(driver.window_handles[0])
            time.sleep(2)

if hotel_data:
    pd.DataFrame(hotel_data).to_csv('hotels_details.csv',mode='a',header=not os.path.exists('hotels_details.csv'),index=False)
if hotel_reviews_data:
    reviews_df=pd.DataFrame([{'name':item['name'],**{f'review_{i+1}':review for i,review in enumerate(item['reviews'])}} for item in hotel_reviews_data])
    reviews_df.to_csv('hotels_reviews.csv',mode='a',header=not os.path.exists('hotels_reviews.csv'),index=False)

driver.quit()
