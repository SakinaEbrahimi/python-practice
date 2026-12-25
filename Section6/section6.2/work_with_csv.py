import csv
input_path = "data/study_logs.csv"


selected = []
with open(input_path, "r", newline="", encoding="utf-8") as source:
    reader = csv.DictReader(source)
    for row in reader:
        minutes = int(row["minutes"])
        if minutes >= 30:
            selected.append(row)


print(selected)

fields = ["subject", "minutes"]
with open("reports/session.csv", "w", newline="",encoding="utf-8") as target:
    writer = csv.DictWriter(target, fieldnames = fields) 
    writer.writeheader()
    writer.writerows(selected)
