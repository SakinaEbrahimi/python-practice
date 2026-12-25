import csv
import json

valid_records = []
rejected_records = 0
valid_units = 0
try:
    with open("data/supplies.csv", "r", newline="", encoding="utf-8")as source:
        reader = csv.DictReader(source)

        for row in reader:
            try:
                units = int(row["units"])

                if units < 0:
                    rejected_records += 1
                    continue

                valid_records.append(row)
                valid_units += units
            except ValueError:
                rejected_records += 1

    
    with open("reports/verified_supplies.json", "w", encoding="utf-8")as target:
        json.dump(valid_records, target)

except FileNotFoundError:
    print("Input file missing")

else:
    print("SUPPLY CHECK")
    print("Accepted:",len(valid_records))
    print("Rejected:",rejected_records)
    print("Units:",valid_units)
    print("Saved:", "reports/verified_supplies.json")


# 1. "five" is not a number, so it raises ValueError.
#    -2 is a number, so we check it with if.

# 2. Zero is valid because it is not negative.
#    We store units as an integer.

# 3. We read the input first to avoid losing old output data.
