import csv

total_pages = 0
selected = []
with open("data/reading_log.csv", "r", newline="", encoding="utf-8") as source:
    reader = csv.DictReader(source)
    for row in reader:
        total_pages += int(row["pages"]) # Data saved as string in csv file so need to change page to integer
        if int(row["pages"]) >= 10:
            selected.append(row)


fields = ["book", "pages"]
with open("reports/reading_picks.csv","w", newline="", encoding="utf-8") as target:
    writer = csv.DictWriter(target, fieldnames=fields)
    writer.writeheader()
    writer.writerows(selected)


print("total pages: " + str(total_pages))
print("Saved: ", "data/reading_picks.csv")