from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd
import time

driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install())
)



driver.get("https://www.imdb.com/chart/top/")

time.sleep(5)

titles = driver.find_elements("tag name", "h3")

movies = []

for title in titles:
    movies.append(title.text)

df = pd.DataFrame(movies, columns=["Movie Name"])

df.to_csv("imdb_movies.csv", index=False)

print("Data Saved Successfully!")

driver.quit()