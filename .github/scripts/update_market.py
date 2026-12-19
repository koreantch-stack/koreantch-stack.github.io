# 코스피·코스닥 지수를 네이버 증권에서 가져와 market.json 에 저장합니다.
import json, urllib.request

PATH = "market.json"
try:
    out = json.load(open(PATH, encoding="utf-8"))
except Exception:
    out = {}

def get(code):
    req = urllib.request.Request(
        "https://polling.finance.naver.com/api/realtime/domestic/index/" + code,
        headers={"User-Agent": "Mozilla/5.0"},
    )
    d = json.load(urllib.request.urlopen(req, timeout=20))["datas"][0]
    cmp_ = d.get("compareToPreviousPrice") or {}
    return {
        "value": d["closePrice"],
        "ratio": str(d.get("fluctuationsRatio", "")),
        "dir": str(cmp_.get("code", "")),
        "status": d.get("marketStatus", ""),
        "at": d.get("localTradedAt", ""),
    }

for key, code in (("kospi", "KOSPI"), ("kosdaq", "KOSDAQ")):
    try:
        out[key] = get(code)
    except Exception as e:
        print("가져오기 실패:", code, e)

if out:
    with open(PATH, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
        f.write("\n")
else:
    raise SystemExit("데이터를 하나도 가져오지 못했습니다")
