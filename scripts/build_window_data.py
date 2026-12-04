"""
從清理後的 90 筆有效申請資料 (data_raw/applications_cleaned.xlsx)：
1. 透過 Google Geocoding API 批次轉換為經緯度 (含地標名稱輔助精準查詢)
2. 嚴格剝離所有個資 (Email、電話、私人姓名、私人門牌)
3. 分級隱私處理：
   - 公共場域/學校/機關/地標：保留公開單位名稱、精準座標、開放 Google 街景
   - 民間住宅/私人社區：座標隨機微偏移 (±0.0022 度，約 200~250m)、去識別化名稱、關閉街景
4. 嚴格落實照片公開授權：不同意公開者強制 photoConsent='denied' 且絕不寫入任何連結
5. 產出乾淨前端用 JSON：public/data/window_data.json
"""
import os
import re
import sys
import json
import time
import math
import hashlib
import urllib.request
import urllib.parse
from collections import Counter
import openpyxl

sys.stdout.reconfigure(encoding="utf-8")

API_KEY = os.environ.get("VITE_GOOGLE_MAPS_KEY", "")
CLEANED_XLSX = r"D:\Jimmy\Project\birdFriendlyWindowVue\data_raw\applications_cleaned.xlsx"
OUT_JSON = r"D:\Jimmy\Project\birdFriendlyWindowVue\public\data\window_data.json"
CACHE_PATH = r"D:\Jimmy\Project\birdFriendlyWindowVue\data_raw\geocode_cache.json"

os.makedirs(os.path.dirname(OUT_JSON), exist_ok=True)


def load_cache():
    if os.path.exists(CACHE_PATH):
        with open(CACHE_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}


def save_cache(cache):
    with open(CACHE_PATH, "w", encoding="utf-8") as f:
        json.dump(cache, f, ensure_ascii=False, indent=2)


def geocode_address(query_text, cache):
    key = query_text.strip()
    if key in cache:
        return cache[key]

    url = (
        "https://maps.googleapis.com/maps/api/geocode/json?"
        f"address={urllib.parse.quote(key)}&key={API_KEY}&language=zh-TW&region=tw"
    )
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=12) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            if data.get("status") == "OK" and data.get("results"):
                loc = data["results"][0]["geometry"]["location"]
                res = {"lat": round(loc["lat"], 6), "lng": round(loc["lng"], 6), "status": "OK"}
                cache[key] = res
                time.sleep(0.05)
                return res
            else:
                return {"lat": None, "lng": None, "status": data.get("status", "ERR")}
    except Exception as e:
        return {"lat": None, "lng": None, "status": str(e)}


def deterministic_jitter(seed_str, lat, lng):
    """對私人住宅座標進行可重現的微偏移 (~220 公尺)，保護隱私又不影響全台/縣市分布感。"""
    h = int(hashlib.md5(seed_str.encode("utf-8")).hexdigest()[:8], 16)
    angle = (h % 360) * math.pi / 180.0
    dist_deg = 0.0020 + ((h >> 8) % 100) * 0.000008  # 約 220m ~ 300m
    return round(lat + dist_deg * math.sin(angle), 5), round(lng + dist_deg * math.cos(angle), 5)


def extract_public_name(raw_unit, raw_rec, venue_type, region):
    """從申請人/單位與收件人中提煉乾淨的公開單位名稱（去除個人姓名與多餘斜線備註）。"""
    combined = f"{raw_unit} {raw_rec}"
    # 常見學校或公家單位關鍵字
    public_keywords = [
        "國小", "國中", "高中", "高職", "大學", "中學", "學校", "學院", "實中", "附中", "國中小",
        "博物", "故宮", "公園", "管理局", "管理處", "農場", "遊客中心", "給水廠", "水庫",
        "研究所", "中研院", "中心", "基金會", "電臺", "電台", "教會", "信友堂", "藥局",
        "培力", "經國館", "展示館", "展館", "古蹟", "紅毛城", "向山", "清境", "參山", "訓練中心",
        "初衷", "門市", "店"
    ]

    # 切分 "姓名/單位" 格式，優先取含機構關鍵字的段落
    candidates = re.split(r"[/／（(）)\n]+", raw_unit)
    for part in candidates:
        p = part.strip()
        p = re.sub(r"重複.*", "", p).strip()
        p = re.sub(r"(總務處|學務處|教務處|輔導室|衛生組|事務組|訓導組|營運行銷組|企劃科|管理科|教學研究組|觀光行政組|生物老師|主任|老師|組長)$", "", p).strip()
        if any(kw in p for kw in public_keywords) and len(p) >= 3:
            return p

    # 再從收件人找
    for part in re.split(r"[/／（(）)\n]+", raw_rec):
        p = part.strip()
        p = re.sub(r"(總務處|學務處|教務處|輔導室|衛生組|事務組|收)$", "", p).strip()
        if any(kw in p for kw in public_keywords) and len(p) >= 3:
            return p

    # 若場域本身有明確地標描述
    if "淡水紅毛城" in venue_type:
        return "淡水紅毛城（新北市立淡水古蹟博物館）"
    if "向山" in venue_type:
        return "日月潭向山行政暨遊客中心"
    if "經國館" in venue_type:
        return "金門國家公園・經國先生紀念館"

    return None


def classify_record(raw_unit, raw_rec, venue_type, region):
    """分類為 school / landmark / commercial / residence，並判斷是否為公共場域。"""
    text = f"{venue_type} {raw_unit} {raw_rec}"

    # 1. 校園
    school_kws = ["校園", "國小", "國中", "高中", "高職", "大學", "中學", "學校", "學院", "附中", "國中小", "國校", "活動中心", "校區"]
    if any(kw in text for kw in school_kws):
        name = extract_public_name(raw_unit, raw_rec, venue_type, region) or f"{region}響應校園"
        return "school", "各級校園", True, name

    # 2. 公有建築、生態場域與文化地標
    landmark_kws = [
        "故宮", "博物", "公園", "遊客中心", "管理局", "管理處", "農場", "水庫", "給水廠",
        "中研院", "研究院", "訓練中心", "古蹟", "紅毛城", "向山", "清境", "電臺", "電台",
        "經國館", "展示館", "展館", "機關", "行政法人", "培力中心", "基金會", "信友堂"
    ]
    if any(kw in text for kw in landmark_kws):
        name = extract_public_name(raw_unit, raw_rec, venue_type, region) or f"{region}公有示範場域"
        return "landmark", "公有與生態地標", True, name

    # 3. 友善店面/商業空間
    if "店面" in venue_type or "藥局" in text or "初衷" in text:
        name = extract_public_name(raw_unit, raw_rec, venue_type, region) or f"{region}友善店面"
        return "commercial", "友善店面與辦公", True, name

    # 4. 私人住宅/社區 (嚴格去識別化)
    sub_label = "透天住宅" if "透天" in venue_type else ("社區大樓" if any(k in venue_type for k in ["社區", "大樓", "公寓", "華夏"]) else "民間場域")
    return "residence", "民間住宅與社區", False, f"{region}｜{sub_label}（公民響應）"


def clean_collision_label(raw_text):
    t = (raw_text or "").strip()
    if "兩種以上" in t or "以上皆是" in t or "ABC" in t:
        return "曾發生兩種以上鳥撞狀況"
    if "五色鳥" in t or "鳳頭蒼鷹" in t:
        return "曾發生五色鳥撞窗死亡與鳳頭蒼鷹撞窗"
    if "撿拾過受傷" in t:
        return "曾撿拾受傷或死亡野鳥"
    if "直接撞上" in t:
        return "曾目擊野鳥直接撞窗"
    if "撞擊痕跡" in t or "粉拓印" in t:
        return "玻璃留有羽毛或粉拓印痕跡"
    if "敲玻璃" in t:
        return "曾發生野鳥反覆敲擊玻璃"
    if "教學" in t or "教育宣導" in t:
        return "預防與環境教育宣導"
    return "高反光玻璃潛在窗殺風險"


def main():
    wb = openpyxl.load_workbook(CLEANED_XLSX, data_only=True)
    ws = wb["有效通過資料"]
    rows = list(ws.iter_rows(min_row=2, values_only=True))
    print(f"讀取有效資料共 {len(rows)} 筆...")

    cache = load_cache()
    records = []
    region_counter = Counter()
    category_counter = Counter()
    total_sheets = 0
    had_collision_count = 0
    q2_counter = Counter()
    q3_counter = Counter()
    source_counter = Counter()

    # 精選指標地標匹配關鍵字 (供地圖快速飛往傳送門使用)
    featured_specs = [
        ("npm", "國立故宮博物院", "故宮博物院", "台北", "國寶級博物館率先於園區建築貼上防撞點，展現文化與生態共融。"),
        ("hongmao", "淡水紅毛城", "淡水古蹟博物館", "新北", "百年古蹟領事官邸 2 樓玻璃響應改造，守護淡水河口周邊野鳥。"),
        ("feitsui", "臺北翡翠水庫", "翡翠水庫", "新北", "大台北重要水源保護區與生態敏感帶，公部門率先落實友善窗戶。"),
        ("xiangshan", "日月潭向山遊客中心", "向山", "南投", "知名清水模與大面積落地玻璃建築，為水岸觀光地標立下典範。"),
        ("ntu_farm", "臺大山地實驗農場", "山地實驗農場", "南投", "梅峰高海拔山林生態重鎮，守護台灣珍貴中高海拔山鳥。"),
        ("cingjing", "清境農場", "清境農場", "南投", "高山觀光場域與國民賓館同步響應，降低山區透明玻璃風險。"),
        ("kinmen", "金門國家公園", "金門國家公園", "金門", "跨海離島示範！經國館與中山林遊客中心攜手守護候鳥重要驛站。"),
        ("matsu", "馬祖東引國中小", "東引", "馬祖", "全計畫最北離島據點！將防窗殺行動與環境教育扎根前線校園。"),
    ]
    featured_found = {}

    for idx, row in enumerate(rows, start=1):
        # row[0]=原始列號, row[1]=照片公開權限判定, row[2:]=原始CSV欄位
        pub_flag = str(row[1] or "").strip()
        raw = row[2:]

        app_id = str(raw[1] or "").strip()
        q2 = str(raw[5] or "").strip()
        q3 = str(raw[6] or "").strip()
        raw_unit = str(raw[8] or "").strip()
        region = str(raw[10] or "").strip()
        venue_type = str(raw[11] or "").strip()
        collision_raw = str(raw[12] or "").strip()
        sheets_raw = str(raw[14] or "").strip()
        raw_addr = str(raw[15] or "").strip()
        raw_rec = str(raw[16] or "").strip()
        source_raw = str(raw[20] or "").strip()

        # 解析片數
        m_s = re.match(r"^(\d+)", sheets_raw)
        sheets = int(m_s.group(1)) if m_s else 1
        total_sheets += sheets

        # 統計題目與管道
        q2_counter[q2] += 1
        q3_counter[q3] += 1
        if "公文" in source_raw:
            source_counter["公文系統"] += 1
        elif "臉書" in source_raw or "FB" in source_raw.upper():
            source_counter["社群臉書"] += 1
        elif "親友" in source_raw or "推薦" in source_raw:
            source_counter["親友同事推薦"] += 1
        elif source_raw:
            source_counter["網路搜尋與其他"] += 1

        # 判斷曾發生鳥撞
        if not ("擔心" in collision_raw or "教學" in collision_raw or "教育宣導" in collision_raw):
            had_collision_count += 1

        # 分類與去識別化名稱
        cat_id, cat_label, is_public, display_name = classify_record(raw_unit, raw_rec, venue_type, region)
        region_counter[region] += 1
        category_counter[cat_id] += 1

        # 照片授權狀態 (嚴格把關：不同意公開絕不保留任何連結)
        if "不同意" in pub_flag:
            photo_consent = "denied"
        elif "需標註" in pub_flag:
            photo_consent = "credit_required"
        else:
            photo_consent = "public"

        # 地理編碼 (優先以收件地址查詢；若地址過短則輔以單位名稱+縣市)
        clean_addr = re.sub(r"[\(（].*?[\)）]", "", raw_addr).strip()
        query = clean_addr if len(clean_addr) >= 6 else f"{region} {display_name}"
        geo = geocode_address(query, cache)
        if geo["lat"] is None and is_public:
            geo = geocode_address(f"台灣 {region} {display_name}", cache)
        if geo["lat"] is None:
            geo = geocode_address(f"台灣 {region}", cache)

        lat, lng = geo["lat"], geo["lng"]

        # 私人住宅微偏移座標以保護個資
        if not is_public and lat is not None and lng is not None:
            lat, lng = deterministic_jitter(app_id or f"row_{idx}", lat, lng)

        rec_obj = {
            "id": app_id or f"REC_{idx:03d}",
            "region": region,
            "category": cat_id,
            "categoryLabel": cat_label,
            "displayName": display_name,
            "lat": lat,
            "lng": lng,
            "sheets": sheets,
            "areaSqm": round(sheets * 0.72, 2),
            "collisionStatus": clean_collision_label(collision_raw),
            "isPublicVenue": is_public,
            "allowStreetView": is_public,
            "photoConsent": photo_consent,
            "beforePhoto": None,  # 預留未來公開圖床連結；不同意者永為 null
            "afterPhoto": None,   # 敬請期待
        }
        records.append(rec_obj)

        # 檢查是否為精選指標地標
        combined_text = f"{raw_unit} {raw_rec} {venue_type} {raw_addr}"
        for fid, flabel, kw, fregion, fdesc in featured_specs:
            if fid not in featured_found and kw in combined_text and lat is not None:
                featured_found[fid] = {
                    "id": fid,
                    "recordId": rec_obj["id"],
                    "label": flabel,
                    "region": fregion,
                    "lat": lat,
                    "lng": lng,
                    "description": fdesc,
                    "sheets": sheets,
                }

        if idx % 15 == 0 or idx == len(rows):
            print(f"  進度: {idx}/{len(rows)} ({display_name} -> {lat}, {lng})")

    save_cache(cache)

    # 計算精準摘要數據
    total_n = len(records)
    q3_inside = sum(v for k, v in q3_counter.items() if "內側" in k)
    q3_both = sum(v for k, v in q3_counter.items() if "兩側" in k)
    q3_wrong = q3_inside + q3_both
    q2_raptor = sum(v for k, v in q2_counter.items() if "猛禽" in k)
    q2_wrong = total_n - sum(v for k, v in q2_counter.items() if "5×5" in k or "5x5" in k)

    # 保持精選地標固定順序
    featured_list = [featured_found[spec[0]] for spec in featured_specs if spec[0] in featured_found]

    output = {
        "generatedAt": "2026-12-04",
        "summary": {
            "totalApplications": total_n,
            "totalSheets": total_sheets,
            "totalAreaSqm": round(total_sheets * 0.72, 1),
            "totalRegions": len(region_counter),
            "schoolCount": category_counter["school"],
            "schoolPct": round(category_counter["school"] / total_n * 100, 1),
            "landmarkCount": category_counter["landmark"],
            "residenceCount": category_counter["residence"],
            "commercialCount": category_counter["commercial"],
            "hadCollisionCount": had_collision_count,
            "hadCollisionPct": round(had_collision_count / total_n * 100, 1),
            "quizStats": {
                "q2RaptorMythPct": round(q2_raptor / total_n * 100, 1),
                "q2WrongPct": round(q2_wrong / total_n * 100, 1),
                "q3WrongSidePct": round(q3_wrong / total_n * 100, 1),
                "q3InsidePct": round(q3_inside / total_n * 100, 1),
                "q3BothPct": round(q3_both / total_n * 100, 1),
            },
            "regionBreakdown": [
                {"region": k, "count": v} for k, v in region_counter.most_common()
            ],
            "sourceBreakdown": [
                {"source": k, "count": v} for k, v in source_counter.most_common()
            ],
        },
        "featuredLandmarks": featured_list,
        "records": records,
    }

    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(output, f, ensure_ascii=False, indent=2)

    valid_geo = sum(1 for r in records if r["lat"] is not None and r["lng"] is not None)
    print(f"\n=== 完成！已輸出 {OUT_JSON} ===")
    print(f"總筆數: {total_n}，成功具備座標: {valid_geo}/{total_n}")
    print(f"精選指標地標配對數: {len(featured_list)}/{len(featured_specs)}")
    for fl in featured_list:
        print(f"  - {fl['label']} ({fl['region']}): {fl['lat']}, {fl['lng']}")


if __name__ == "__main__":
    main()
