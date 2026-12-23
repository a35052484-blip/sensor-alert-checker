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

from html import escape

alert_count = sum(temp > THRESHOLD for _, temp in records)
cards = [
    ("기록 수", f"{len(records)}개"),
    ("평균 온도", f"{average:.1f}도" if records else "없음"),
    ("최고 온도와 시간", f"{maximum:.1f}도 · {max(records, key=lambda record: record[1])[0]}" if records else "없음"),
    ("경보 수", f"{alert_count}회"),
]
card_html = "".join(f'<article><small>{label}</small><strong>{value}</strong></article>' for label, value in cards)
scale = max([THRESHOLD, 1] + [temp for _, temp in records])
bars = []
rows = []
for time, temp in records:
    status = "경보" if temp > THRESHOLD else "정상"
    color = "alarm" if temp > THRESHOLD else ""
    width = max(0, temp / scale * 100)
    bars.append(f'<div class="barrow"><span>{escape(time)}</span><div class="track"><div class="bar {color}" style="width:{width:.2f}%"></div></div><b>{temp:.1f}°C</b></div>')
    rows.append(f'<tr><td>{escape(time)}</td><td>{temp:.1f}°C</td><td class="{color}">{status}</td></tr>')
html = f"""<!doctype html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{escape(TITLE)}</title>
<style>
*{{box-sizing:border-box}}body{{margin:0;background:#eef4fb;color:#172b45;font-family:system-ui,sans-serif}}header{{background:#174b91;color:white;padding:28px 5%}}header h1{{margin:0;font-size:clamp(22px,4vw,32px)}}header p{{margin:8px 0 0;color:#dbeafe}}main{{max-width:1050px;margin:auto;padding:24px}}.cards{{display:grid;grid-template-columns:repeat(auto-fit,minmax(175px,1fr));gap:14px}}article,section{{background:white;border:1px solid #dbe5f0;border-radius:14px;padding:20px}}article small{{color:#526782}}article strong{{display:block;font-size:24px;margin-top:10px}}article:last-child strong{{color:#b91c1c}}section{{margin-top:20px}}h2{{font-size:20px;margin:0 0 16px}}.barrow{{display:grid;grid-template-columns:52px 1fr 78px;align-items:center;gap:12px;margin:12px 0}}.track{{background:#e8eff8;border-radius:5px;overflow:hidden}}.bar{{height:22px;background:#2563eb;border-radius:5px}}.bar.alarm{{background:#dc2626}}table{{width:100%;border-collapse:collapse;text-align:left}}th,td{{padding:10px;border-bottom:1px solid #e5edf5}}th{{background:#eff6ff}}td.alarm{{color:#b91c1c;font-weight:bold}}.legend{{color:#526782;font-size:14px}}@media(max-width:480px){{main{{padding:12px}}section{{padding:12px}}.barrow{{gap:6px;grid-template-columns:45px 1fr 65px}}}}
</style></head><body><header><h1>{escape(TITLE)}</h1><p>센서 온도 모니터링 · 경보 기준 {THRESHOLD}°C 초과</p></header><main>
<div class="cards">{card_html}</div>
<section><h2>시간별 온도 그래프</h2><p class="legend">파란색: 정상 · 빨간색: 경보</p>{''.join(bars)}</section>
<section><h2>전체 기록</h2><table><thead><tr><th>시간</th><th>온도</th><th>상태</th></tr></thead><tbody>{''.join(rows)}</tbody></table></section>
</main></body></html>"""
Path(__file__).with_name("report.html").write_text(html, encoding="utf-8")
