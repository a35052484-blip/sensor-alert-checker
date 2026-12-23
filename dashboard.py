import csv
from pathlib import Path

THRESHOLD = 58
TITLE = "황우진의 스마트 온도 관제판"

with Path(__file__).with_name("sensor_log.csv").open(newline="", encoding="utf-8-sig") as file:
    records = [(row["시간"], float(row["온도"])) for row in csv.DictReader(file)]

records.sort()
print("=" * 40)
print(TITLE)
print("=" * 40)
print(f"기록 수: {len(records)}개")
if records:
    average = sum(temp for _, temp in records) / len(records)
    time, maximum = max(records, key=lambda record: record[1])
    print(f"평균 온도: {average:.1f}도")
    print(f"최고 온도: {maximum:.1f}도 ({time})")
else:
    print("평균 온도: 없음")
    print("최고 온도: 없음")
print(f"경보 수: {sum(temp > THRESHOLD for _, temp in records)}회")

print("\n시간별 온도 상황판")
for time, temp in records:
    bar = "■" * max(0, int(temp - 45))
    alert = " 경보" if temp > THRESHOLD else ""
    print(f"{time} {temp:.1f}도 {bar}{alert}")
