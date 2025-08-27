from bs4 import BeautifulSoup
from bs4 import Tag
import undetected_chromedriver as uc
import re

options = uc.ChromeOptions()
options.add_argument("--headless=new")  # Run in headless mode (optional)
options.add_argument("--disable-blink-features=AutomationControlled")
options.add_argument("--window-size=1920,1080")
options.add_argument("--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")

driver = uc.Chrome(options=options)

url = "https://www.imdb.com/chart/moviemeter/?ref_=hm_nv_menu"
driver.get(url)
response = driver.page_source
soup = BeautifulSoup(response, "html.parser")

#print(soup.prettify())

"""
for movie in top_list:
    for element in movie.descendants:
        if isinstance(element, Tag):
            ranking = element.find("div", class_=re.compile(r".*cli-meter-title-header"))
            rank = ranking.contents[0]
            change = element.find("span")["aria-label"]
            title = element.find("h3", class_=re.compile(r".*ipc-title__text")).contents[0]

    print(f"{rank}:\t{title:50}{change}")
    print(title)
"""
    
ranks = soup.find_all("div", class_=re.compile(r".*cli-meter-title-header"))
title_elements = soup.find_all("h3", class_=re.compile(r".*ipc-title__text--reduced"))
rating_elements = soup.find_all("span", class_=re.compile(r".*ipc-rating-star--rating"))
votecount_elements = soup.find_all("span", class_=re.compile(r".*ipc-rating-star--voteCount"))

titles = []
for title in title_elements:
    if title.string != "IMDb Charts":
        titles.append(title.string)

ratings = []
for rating in rating_elements:
    if "." in rating.string:
        ratings.append(rating.contents[0])
    else:
        ratings.append(" (?)")

votecounts = []
for votecount in votecount_elements:
    if ")" in votecount.contents[0]:
        votecount.contents[0]
        votecounts.append(votecount.contents[0])
    else:
        votecounts.append(" (?)")

i = 0
for ranking in ranks:
    if i <= 75:
        rank = re.findall(r"(\d+)", ranking.contents[0])[0]
        for child in ranking.children:
            if isinstance(child, Tag):
                if child.has_attr("aria-label"):
                    if child["aria-label"] != "IMDb Charts": change = child["aria-label"]

        print(f"{rank:2}:\t{titles[i]:50}{ratings[i]:4}{votecounts[i]:13}{change}")
        i += 1