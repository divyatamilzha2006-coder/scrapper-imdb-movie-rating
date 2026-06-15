from selenium import webdriver
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
import pandas as pd
import time

service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

driver.get("https://www.imdb.com/chart/top")
time.sleep(3)

movies = driver.find_elements(By.XPATH, "//tbody/tr")

titles = []
ratings = []

for movie in movies:
    try:
        title = movie.find_element(By.XPATH, ".//td[2]").text
        rating = movie.find_element(By.XPATH, ".//td[3]").text
        
        titles.append(title)
        ratings.append(rating)
    except:
        continue

df = pd.DataFrame({
    "Movie": titles,
    "Rating": ratings
})

df.to_csv("movies.csv", index=False)

print("Done")
driver.quit()