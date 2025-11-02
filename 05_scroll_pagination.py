from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get('https://www.daraz.com.bd/products/parachute-coconut-oil-easy-jar-500ml-i513892555-s2468572072.html')

driver.maximize_window()

height = driver.execute_script('return document.body.scrollHeight')

print(height)

for i in range(0,height+1300,60):
      driver.execute_script(f'window.scrollTo(0,{i});')
      time.sleep(0.5)     #load time

comments = driver.find_elements(By.CLASS_NAME,'content')

#Check how many buttons there are(< 1,2,3,4...32 >)
total_button = driver.find_elements(By.CLASS_NAME,'next-pagination-item')
print(f"Button:{len(total_button)}")  

all_comments = []
for i in comments:
      all_comments.append(i.text)

print(f"All Comments:{all_comments}")

time.sleep(10)


