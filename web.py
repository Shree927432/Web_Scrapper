from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pandas as pd
import re

urls = ["https://www.khanacademy.org/math/geometry-home",
        "https://www.khanacademy.org/math/algebra-home",
]


def create_file_name(url):
    slug = url.rstrip("/").split("/")[-1]
    slug = re.sub(r"[^a-zA-Z0-9_-]", "_", slug)
    return f"{slug}_headings.xlsx"


for url in urls:
    driver = webdriver.Chrome()
    driver.get(url)

    try:
        WebDriverWait(driver, 15).until(
            EC.presence_of_all_elements_located((By.CSS_SELECTOR, "h2, h3"))
        )

        heading_elements = driver.find_elements(By.CSS_SELECTOR, "h2, h3")

        rows = []
        current_h2 = ""

        for element in heading_elements:
            tag_name = element.tag_name.lower()
            text = element.text.strip()

            if not text:
                continue

            if tag_name == "h2":
                current_h2 = text
            elif tag_name == "h3":
                rows.append({
                    "H2 Category": current_h2,
                    "H3 Subcategory": text,
                })

        if rows:
            df = pd.DataFrame(rows)
            file_name = create_file_name(url.split("/")[-1])
            df.to_excel(file_name, index=False)
            print(f"Saved {len(rows)} h3 headings with h2 categories from {url} to {file_name}")
        else:
            print(f"No visible h2/h3 structure found on {url}")
    except Exception as e:
        print(f"Error while scraping {url}: {e}")
    finally:
        driver.quit()