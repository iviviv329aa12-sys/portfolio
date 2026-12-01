# 学习作品集

## 1. 客户消息批量分类
`classify.py`：读取 messages.txt，按关键词分类，统计数量并导出 CSV。

运行：`python3 classify.py`
边界：只认关键词，看不懂否定句（如“我不想退款”会误判）。

## 2. GitHub 项目查询
`api.py`：调用公开接口批量查询项目收藏数和复制次数，导出 CSV，单个失败不中断。
列表中的 n8n-io/abc123 是故意写错的名字，用来演示异常处理。

运行：`python3 api.py`

## 3. 网页自动化：名言采集
`quotes_scraper.py`：用 Playwright 控制 Chrome，自动翻页读取练习网站
quotes.toscrape.com 的名言和作者，导出 CSV（本次 100 条）。

准备：安装 Google Chrome，运行 `pip install playwright`
运行：`python3 quotes_scraper.py`
边界：只针对该练习网站；网页结构改变后需要调整定位条件。