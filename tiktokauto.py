import random
import time
from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

def scrolling():
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    options.add_argument("--log-level=3")

    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

    try:
        rand_time_val = random.randint(10, 100)
        url = "https://www.tiktok.com/foryou"
        driver.get(url)

        time.sleep(10)

        T = 0

        while True:
            videos = driver.find_elements(By.TAG_NAME, 'video')
            current_video = None

            for vid in videos:
                if vid.is_displayed():
                    current_video = vid
                    break

            if current_video:
                duration = current_video.get_property('duration')
                current_time = current_video.get_property('currentTime')

                if duration:
                    T += duration
                    sleep_time = duration - current_time

                    if sleep_time <= 0:
                        sleep_time = 5

                    time.sleep(sleep_time + 0.5)
                else:
                    time.sleep(5)
            else:
                time.sleep(2)

            driver.find_element(By.TAG_NAME, 'body').send_keys(Keys.ARROW_DOWN)
            time.sleep(1)

            if T > rand_time_val:
                driver.quit()
                break

    except KeyboardInterrupt:
        driver.quit()
    except Exception:
        driver.quit()