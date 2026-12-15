import time
import requests
from bs4 import BeautifulSoup
import pandas as pd

BASE_URL = "https://www.themealdb.com"
LETTERS = ["a", "b", "c"]


def scrape_recipes(letters: list[str]) -> list[dict]:
    recipes = []

    for letter in letters:
        url = f"{BASE_URL}/browse/letter/{letter}"
        print(f"Парсим букву '{letter.upper()}': {url}")
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()
        except requests.RequestException as e:
            print(f"Ошибка на букве {letter}: {e}")
            continue

        soup = BeautifulSoup(response.text, "html.parser")
        links = soup.find_all("a")

        for link in links:
            href = link.get("href", "")
            title = link.get_text(strip=True)

            if "/meal/" in href and title:
                full_url = href if href.startswith("http") else f"{BASE_URL}/{href.lstrip('/')}"
                recipes.append({
                    "Letter": letter.upper(),
                    "Dish": title,
                    "Link": full_url,
                })

        time.sleep(1)

    return recipes


def save_to_excel(data: list[dict], filename: str = "recipes.xlsx") -> None:
    df = pd.DataFrame(data)
    df.to_excel(filename, index=False)
    print(f"Готово! Сохранено {len(data)} рецептов в {filename}")


if __name__ == "__main__":
    all_recipes = scrape_recipes(LETTERS)
    save_to_excel(all_recipes)