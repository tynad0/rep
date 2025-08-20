import requests
from bs4 import BeautifulSoup
import time
import os
import pandas

parser_start = time.time()

def fetch_data() -> list:

    # Все собранные данные о товаре
    all_data = []

    # Создаем сессию 
    with requests.Session() as s:
        s.headers.update({
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/129.0.0.0 Safari/537.36"
        })

        try:
            page = 1
            response = s.get(f"https://www.labirint.ru/genres/2308/?page={page}")
            response.raise_for_status()

            soup = BeautifulSoup(response.text, "lxml")

            while True:
                # Нахожу товары на странице
                all_products = soup.find(id="catalog").find_all(class_="genres-carousel__item")
                # Нахожу кнопку
                ebabled_next_btn = soup.find("a", class_="pagination-next__text")

                # Обрабатываю все товары на странице
                for product in all_products:
                    title = product.find(class_="product-title").text
                    author = product.find(class_="product-author")
                    # Вставляю ссылку продукта в новый URL
                    product_link = product.find(class_="product-title-link").get("href")
                    product_full_link = f"https://www.labirint.ru{product_link}"
                    # Новый запрос (внутренний)
                    response = s.get(product_full_link).text
                    soup = BeautifulSoup(response, "lxml")

                    price_area = soup.find("section", class_="area-price")
                    if price_area:
                        prices_block = price_area.find("div", class_="_prices_zuu52_13")
                        price_new = prices_block.find("div", class_="rubl text-bold-28-md-32").get_text(strip=True) if prices_block else None
                        price_old = prices_block.find("div", class_="_priceBase_zuu52_19").get_text(strip=True) if prices_block else None
                        discount = price_area.find("div", class_="_discount_zuu52_25").get_text(strip=True) if price_area.find("div", class_="_discount_zuu52_25") else None
                    else:
                        price_new = price_old = discount = None


                    # (Для проверки)
                    # print(f"{price_new} -> {price_old} {discount}")


                    # Проверка на наличие автора
                    author_a = author.find("a") if author else None
                    author_span = author_a.get("title") if author_a else None
                    author_link = author_a.get("href") if author_span else None
                    
                    print(
                        f"{author_span}..."
                    )

                    # Добавляем обработанные даныные в список 
                    all_data.append(
                        {
                            "title": title,
                            "author" : author_span,
                            "author_link": f"https://www.labirint.ru{author_link}" if author_link else None,
                            "price_new": price_new,
                            "price_old": price_old,
                            "discount": discount
                        }
                    )

                # Пропаршенная страница
                print(f"--- Страница {page} обработана! ---")
                time.sleep(1)

                # Если есть кнопка, то парсим след страницу обновив суп
                #   (На последней странице не было кнопки, лишь блок со <span> с атрибуттом disabled!)
                if ebabled_next_btn:
                    page = page + 1
                    response = s.get(f"https://www.labirint.ru/genres/2308/?page={page}")
                    time.sleep(1)
                    response.raise_for_status()
                    soup = BeautifulSoup(response.text, "lxml")
                    
                else:
                    break
            print("Страниц больше нет!")

        except requests.exceptions.HTTPError as exc:
            print(exc.response.status_code)

    return all_data    


if __name__ == "__main__":
    data = fetch_data()

    if not os.path.exists("./src"):
        os.mkdir("./src")

    # utf-8-sig чтобы другие программы понимали 
    df = pandas.DataFrame(data)
    df.to_csv("./src/output.csv", index=False, encoding="utf-8-sig")
    df.to_excel("./src/output.xlsx", index=False)
    df.to_json("./src/output.json",orient="records", indent=4, force_ascii=False)

    parser_time_result = time.time() - parser_start
    parser_time_result = time.time() - parser_start

    minutes = int(parser_time_result // 60)
    seconds = int(parser_time_result % 60) 

    print(f"Спарсил за: {minutes} мин {seconds} сек")

    print(parser_time_result)
