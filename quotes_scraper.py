import csv
from playwright.sync_api import sync_playwright, Error

count = 0

with sync_playwright() as p:
    browser = p.chromium.launch(channel="chrome", headless=False)
    page = browser.new_page()

    with open("quotes.csv", "w", encoding="utf-8-sig", newline="") as out:
        writer = csv.writer(out)
        writer.writerow(["序号", "作者", "名言"])
        try:
            page.goto("https://quotes.toscrape.com")
            while True:
                for quote in page.locator("div.quote").all():
                    text = quote.locator("span.text").inner_text()
                    author = quote.locator("small.author").inner_text()
                    count = count + 1
                    writer.writerow([count, author, text])

                next_link = page.locator("li.next a")
                if next_link.count() == 0:
                    break
                current = page.url                              # 点击前记下地址
                next_link.click()                               # 点下一页
                page.wait_for_url(lambda url: url != current)   # 等地址变得不一样
        except Error as error:
            print("网页操作失败：", error)

    browser.close()

print("共写入", count, "条")