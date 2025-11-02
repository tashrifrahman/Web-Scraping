from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import requests
import time
import os

# Create Chrome driver
options = Options()
options.add_argument("--start-maximized")
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

# Step 1: Go to Daraz sunglass page
driver.get("https://www.daraz.com.bd/catalog/?spm=a2a0e.tm80335411.search.d_go&q=sunglass")
time.sleep(5)  # give time to load

# Step 2: Scrape a few product titles
text_list = []
for i in range(1, 3):
    try:
        j = str(i)
        xpath = f'//*[@id="root"]/div/div[2]/div[1]/div/div[1]/div[1]/div/div[1]/div/div/span[{j}]'
        text = driver.find_element(By.XPATH, xpath).text
        text_list.append(text)
    except Exception as e:
        print("Failed to get text:", e)
print("Collected Texts:", text_list)

# Step 3: Get first product link
try:
    product = driver.find_element(By.XPATH,
        '//*[@id="root"]/div/div[2]/div[1]/div/div[1]/div[2]/div[1]/div/div/div[2]/div[2]/a'
    )
    link = product.get_attribute("href")
    print("Product link:", link)
    driver.get(link)
except Exception as e:
    print("Failed to open product:", e)

time.sleep(5)

# Step 4: Scrape first image URL and download
try:
    # Find product image (adjust selector if fails)
    img = driver.find_element(By.CSS_SELECTOR, "img.gallery-preview-panel__image")
    img_url = img.get_attribute("src")
    print("Image URL:", img_url)

    # Download the image
    response = requests.get(img_url)
    if response.status_code == 200:
        os.makedirs("images", exist_ok=True)
        file_path = os.path.join("images", "product.jpg")
        with open(file_path, "wb") as f:
            f.write(response.content)
        print(f"Image downloaded successfully: {file_path}")
    else:
        print("Failed to download image:", response.status_code)
except Exception as e:
    print("Error while scraping image:", e)

# Step 5: Close browser
driver.quit()
