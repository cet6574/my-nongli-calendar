import re
import urllib.request

URL = "https://yangh9.github.io/ChinaCalendar/cal_lunar.ics"
OUT = "lunar_short.ics"

data = urllib.request.urlopen(URL).read().decode("utf-8")

def clean(match):
    line = match.group(1)
    # 取『...』之后的部分,即农历日期
    m = re.search(r"』\s*(.+)$", line)
    if m:
        text = re.sub(r"\s+", "", m.group(1))   # 去掉所有空格
        return "SUMMARY:" + text                # 如 "正月初一"
    return "SUMMARY:" + line                    # 格式异常时原样保留

data = re.sub(r"^SUMMARY:(.*)$", clean, data, flags=re.MULTILINE)
# 顺手删掉 LOCATION,避免某些 app 把干支当成地点显示
data = re.sub(r"^LOCATION:.*\n?", "", data, flags=re.MULTILINE)

with open(OUT, "w", encoding="utf-8") as f:
    f.write(data)

print("done")

