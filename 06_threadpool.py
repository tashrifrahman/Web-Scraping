from selenium import webdriver
from selenium.webdriver.common.by import By
from concurrent.futures import ThreadPoolExecutor
import threading
import time

link_list = ['https://www.google.com/','https://www.daraz.com.bd/']



def multi_page_scrape(link):
      driver = webdriver.Chrome()
      driver.get(link)
      print(f"{threading.current_thread().name} scrapped")

with ThreadPoolExecutor(max_workers=2) as executor:
      execute = [executor.submit(multi_page_scrape,x) for x in link_list]

time.sleep(20)