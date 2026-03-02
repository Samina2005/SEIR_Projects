from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options


def scrape_url(url):

    options = Options()
    options.add_argument("--headless")   
    options.add_argument("--disable-gpu")

    driver = webdriver.Chrome(options=options)

    try:
        driver.get(url)

        title = driver.title
        body = driver.find_element(By.TAG_NAME, "body").text

        link_elements = driver.find_elements(By.TAG_NAME, "a")
        links = []

        for element in link_elements:
            href = element.get_attribute("href")
            if href:
                links.append(href)

        return title, body, links

    finally:
        driver.quit()


url = input("Enter website URL: ")

title, body, links = scrape_url(url)

print("\nPAGE TITLE:")
print(title)

print("\nBODY:")
print(body)


print("\nLINKS:")
for link in links[:10]:
    print(link)