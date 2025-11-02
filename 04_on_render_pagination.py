from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://quotes.toscrape.com/js/")

while True:
      quotes = driver.find_elements(By.CLASS_NAME,"quote")
      for i in quotes:
            print(i.find_element(By.CLASS_NAME,"text").text)

      next_page = driver.find_elements(By.LINK_TEXT,"Next ->")
      if next_page:
            next_page[0].click()
            time.sleep(2)
      else:
            break
print(f"Total quotes collected : {len(quotes)}")
driver.quit()