input_path = "data/pages.txt"
out_path = "reports/reading_report.txt"

day = 0
pages = 0

with open(input_path, "r", encoding = "utf-8") as source:
    for line in source:
        page = line.strip()
        if page != "":
            day = day + 1
            pages = pages + int(page)


with open(out_path, "w", encoding = "utf-8") as report:
    report.write("READING REPORT \n")
    report.write("Days: " + str(day) + "\n")
    report.write("Pages: " + str(pages) + "\n")



print("Saved: ", out_path)
