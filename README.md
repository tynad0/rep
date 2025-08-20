# 📚 Book Scraper

My **FIRST** Python web scraper for [Labirint.ru](https://www.labirint.ru) that collects **book information** including **title, author, prices, and discounts**, and saves it in the following formats:

- **JSON**
- **CSV**
- **Excel (XLSX)**

---

## ✨ Features

- **Detailed book data** collection from a specific genre.  
- **Automatic pagination** handling.  
- **Author info** with links.  
- **Price tracking**: new price, old price, discounts.  
- **Multiple export formats** for convenient analysis.  

---

## 🛠 Tech Stack

- **Python 3.13+**  
- **requests** – HTTP requests  
- **BeautifulSoup4 (bs4)** – HTML parsing  
- **lxml** – fast parser for HTML/XML  
- **pandas** – data handling & export  
- **time & os** – utilities  

---

## ⏱ Performance

Parsing may take approximately **5+ minutes**, depending on the number of pages.

---

## 📂 Output

All extracted email addresses are saved in the `extracted_emails.txt` file, making it easy to review and use the collected data.

---

## ⚠️ Notes

- At the moment of viewing this project, the scraper **may not work** if the structure of the website has changed.  
- Web pages often update their HTML structure, so some selectors in this parser could become outdated.

---

## 🤝 Contributing

This is my very first web scraper project! Feel free to submit issues or pull requests to help improve it.  
Whether it’s fixing bugs, adding features, or improving documentation — all contributions are welcome!

---

## ✉️ Author

Made by **Amir (tynado)**.  

Thank you :)