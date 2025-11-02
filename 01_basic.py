from selenium import webdriver
import time


driver = webdriver.Chrome()   #client library

driver.get('https://google.com') 

driver.maximize_window()   #full screen show
time.sleep(10)   

