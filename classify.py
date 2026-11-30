
import csv

def classify(message):
    complaint = "退款" in message or "退货" in message or "坏了" in message or "不转" in message
    ask = "多少钱" in message or "价格" in message or "怎么买" in message
    if complaint and ask:
        return "投诉+咨询"
    elif complaint:
        return "投诉"
    elif ask:
        return "咨询"
    else:
        return "其他"


with open("messages.txt", encoding="utf-8") as f:
    messages = [line.strip() for line in f if line.strip()]

stats = {"投诉": 0, "咨询": 0, "投诉+咨询": 0, "其他": 0}
number = 0

with open("result.csv", "w", encoding="utf-8-sig", newline="") as out:
    writer = csv.writer(out)
    writer.writerow(["序号","类别", "消息"])
    for message in messages:
        result = classify(message)
        stats[result] = stats[result] + 1
        number = number + 1
        writer.writerow([number, result, message])

print(stats)
print("已生成 result.csv")