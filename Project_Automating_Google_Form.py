from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# Take User Input
name = input("Enter Your Name : ")
checkbox_choice = input("Enter Checkbox Option (C / Python / C++ / Java) :")
radio_choice = input("Enter Radio Option (ML / SWE / AI / Web Dev) :")

#Launch Chrome
driver = webdriver.Chrome()
driver.maximize_window()

#Open the Google Form 
driver.get("https://forms.gle/xZojC3oGMRp76HYDA")
time.sleep(3)

#Fill the text input
text_input = driver.find_element(By.XPATH, '//*[@id="mG61Hd"]/div[2]/div/div[2]/div[1]/div/div/div[2]/div/div[1]/div/div[1]/input')
text_input.send_keys(name)
time.sleep(3)

#Select a checkbox option
checkbox_choice = checkbox_choice.strip().lower()
if checkbox_choice == "c":
      driver.find_element(By.XPATH, '//*[@id="i12"]/div[2]').click()
elif checkbox_choice == "python":
      driver.find_element(By.XPATH, '//*[@id="i15"]/div[2]').click()
elif checkbox_choice == "c++":
      driver.find_element(By.XPATH, '//*[@id="i18"]/div[2]').click()
elif checkbox_choice == "java":
      driver.find_element(By.XPATH, '//*[@id="i21"]/div[2]').click()
else:
      print("Invalid Checkbox Choice")
time.sleep(2)


#Select a radio button option(ML)
radio_choice = radio_choice.strip().lower()
if radio_choice == "ml":
      driver.find_element(By.XPATH, '//*[@id="i29"]/div[3]/div').click()
elif radio_choice == "swe":
      driver.find_element(By.XPATH, '//*[@id="i32"]/div[3]/div').click()
elif radio_choice == "ai":
      driver.find_element(By.XPATH, '//*[@id="i35"]/div[3]/div').click()
elif radio_choice == "web dev":
      driver.find_element(By.XPATH, '//*[@id="i38"]/div[3]/div').click()
else:
      print("Invalid radio choice")
time.sleep(2)


#Click the Submit button
submit_button = driver.find_element(By.XPATH, '//*[@id="mG61Hd"]/div[2]/div/div[3]/div[1]/div[1]/div/span/span')
submit_button.click()
time.sleep(5)

#Confirm Submission
confirmation_text = driver.find_element(By.XPATH, '/html/body/div[1]/div[2]/div[1]/div/div[3]')
print("Submitted Successfully")
print("Confirmation Message :",confirmation_text.text)
driver.quit()