input_path = 'data/mintues.txt'
out_path = 'reports/study_report.txt'

total = 0 
session = 0
with open(input_path, "r", encoding="utf-8") as source:
    for line in source:
        text = line.strip()
        if text != "" :
            session = session + 1
            total = total + int(text)
    

with open(out_path, "w", encoding="utf-8") as report:
    report.write("Study reports\n")
    report.write("Session: " + str(session) + "\n")
    report.write("Mintues:" + str(total) + "\n")

print("Saved: ", out_path)