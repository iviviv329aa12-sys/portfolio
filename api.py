import json
import urllib.request
import urllib.error
import csv

projects = ["langgenius/dify", "n8n-io/abc123", "n8n-io/n8n"]
number = 0
with open("github.csv", "w", encoding="utf-8-sig", newline="") as out:
    writer = csv.writer(out)
    writer.writerow(["序号", "项目", "收藏数","复制次数"])
    for name in projects:
        number = number + 1
        url = f"https://api.github.com/repos/{name}"
        try:
            with urllib.request.urlopen(url, timeout=10) as response:
                data = json.load(response)
            writer.writerow([number, data["full_name"], data["stargazers_count"], data["forks_count"]])
        except urllib.error.HTTPError as error:
            writer.writerow([number, name, f"查询失败{error.code}", ""])
            print("查询失败：", name, error.code)
        except urllib.error.URLError:
            writer.writerow([number, name, "网络连接失败", ""])
            print("网络连接失败：", name)
    

print("全部查完")
print("已生成 github.csv")

