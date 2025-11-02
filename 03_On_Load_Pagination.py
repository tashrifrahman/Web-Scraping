#types button pagination
# on-load pagination
# on-render pagination
# Scroll Pagination
# Show more pagination


from selenium import webdriver
import time, math, re   # re for regex
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.maximize_window()  

#page number scraping
total_pages = '697 items found in Other Projector Accessories'

#Regex method to find out number from a string
num = int(re.search(r'\d+',total_pages).group())
t_page_num = math.ceil(num / 40)
print(f"Total pages : {t_page_num}")


#Another Method to find out number from a string
'''
t_page = total_pages.split()[0]
t_page_num = math.ceil(int(t_page)/40)
print(t_page_num)
'''


text_list = []

#orginal code for page pagination
for page in range(1,t_page_num + 1):
      p = str(page)
      driver.get(f'https://www.daraz.com.bd/other-projector-accessories/?page={p}')     
      for i in range(1,41):        
            j=str(i)
            text=driver.find_element(By.XPATH,'//*[@id="root"]/div/div[2]/div[1]/div/div[1]/div[2]/div['+j+']/div/div/div[2]/div[2]/a').text
            text_list.append(text)
      
print(text_list)
print(len(text_list))
time.sleep(20)
driver.quit()
