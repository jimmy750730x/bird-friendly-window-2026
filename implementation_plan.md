# 📋 2026《百家貼貼 — 看見玻璃 ◎◎ 看見鳥》一頁式成果策展網站實作計畫書

本計畫書旨在為 **農業部林業及自然保育署 × 社團法人台北市野鳥學會** 合作推動之「百家貼貼 — 友善窗戶改造公民行動計畫」，建置一座兼具**設計美感（Editorial Magazine 編輯策展雜誌風）**、**高度科普互動性**與**行動裝置友善（Mobile-First）**的 Vue 3 一頁式成果宣導網站。

---

## 一、 專案定位與設計定調

* **專案目錄**：`D:\Jimmy\Project\birdFriendlyWindowVue`
* **技術架構**：Vue 3 (`<script setup>`) + Vite + Google Maps JavaScript API + 去識別化靜態 JSON（零 WASM 負擔、手機與 LINE 瀏覽器秒開）
* **受眾比重**：公部門政策成果 **30%** ： 大眾生態科普宣導 **70%**
* **視覺風格**：**第一版 Editorial Magazine（編輯策展雜誌風）**
  * **色彩系統**：紙本米白 `#F7F5F0`（主底色）、林間墨綠 `#1E3A2F`（主文字與標題）、玻璃晴空灰藍 `#7FA6B2`（次要點綴）、暖陶土橘 `#C87D55`（重點標記與按鈕）、極細分隔線 `rgba(30, 58, 47, 0.14)`。
  * **字體系統**：`Noto Serif TC`（思源宋體，主標題與雜誌引言）＋ `Noto Sans TC`（內文與 UI）＋ 等寬數字（數據排版）。
  * **視覺元素**：從印刷原圖 [0902窗貼說明_工作區域 1 複本.jpg](file:///D:/Jimmy/Project/0902窗貼說明_工作區域%201%20複本.jpg)（12402×8770 CMYK）轉檔為 RGB 並精準裁切去背，取出**兩隻手繪鳥插畫、林保署 Logo、台北鳥會 Logo** 作為網頁人文視覺亮點；並以 `5×5 cm` 圓點網格作為極簡幾何裝飾。

---

## 二、 資料處理管線（ETL 與個資保護架構）

為確保**零個資外洩風險**與**行動端極速載入**，採用本地 Python ETL 腳本處理 Google 表單（99 筆申請資料），產出乾淨的 `public/data/window_data.json`：

1. **地址地理編碼（Geocoding）**：
   * 透過 Google Geocoding API 將 99 筆收件／施作地址精準轉換為 WGS84 經緯度（`lat`, `lng`）。
2. **嚴格個資剝離（Privacy by Design）**：
   * **完全移除**：電子郵件、聯絡電話、私人姓名、私人門牌號碼。
   * **分級地圖呈現策略**：
     * **公共場域／學校／機關／地標（約 80 筆）**：保留公開單位名稱、精準座標，並設定 `allowStreetView: true`（可於地圖開啟 Google 街景圖）。
     * **個人住宅／私人社區（約 19 筆）**：座標自動加入隨機微偏移（±200~300 公尺），名稱去識別化為如 `苗栗｜透天住宅（個人響應）`，並設定 `allowStreetView: false`（不暴露住家精準街景與門牌）。
3. **JSON 資料模型規格 (`public/data/window_data.json`)**：
   ```json
   {
     "summary": {
       "totalApplications": 99,
       "totalSheets": 345,
       "totalAreaSqm": 248.4,
       "totalRegions": 17,
       "schoolCount": 58,
       "quizStats": {
         "q2RaptorMythPct": 6.1,
         "q3WrongSidePct": 39.4,
         "q3InsidePct": 21.2,
         "q3BothPct": 18.2
       }
     },
     "featuredLandmarks": [
       { "id": "npm", "label": "國立故宮博物院", "region": "台北", "lat": 25.1023, "lng": 121.5485, ... }
     ],
     "records": [
       {
         "id": "0010818A2",
         "region": "苗栗",
         "category": "residence",
         "categoryLabel": "民間住宅",
         "displayName": "苗栗｜透天住宅（個人響應）",
         "lat": 24.6852,
         "lng": 120.8781,
         "sheets": 2,
         "areaSqm": 1.44,
         "collisionStatus": "曾目擊鳥直接撞上玻璃",
         "isPublicVenue": false,
         "allowStreetView": false,
         "featured": false
       }
     ]
   }
   ```

---

## 三、 一頁式「起、承、轉、合」頁面模組架構

採用元件化設計（`src/components/`），每段之間維持雜誌呼吸留白與清楚的捲動節奏：

| 篇章 | 元件名稱 | 核心內容與互動設計 |
| :--- | :--- | :--- |
| **導覽列** | `EditorialNav.vue` | 頂部極簡透明／磨砂導覽列，左側手繪鳥徽章，右側四章節快速錨點（手機端自動收合為清爽漢堡選單）。 |
| **【起】看不見的隱形高牆** | `HeroSection.vue` | 不對稱雙欄首屏：左側為宋體主標《看見玻璃 ◎◎ 看見鳥》與副標、背景融入淡雅 5×5cm 圓點網格；右側為陽光樹影反光玻璃意象＋手繪鳥插畫點綴。下方接續「為什麼發起行動」引言區，引用 **85%+ 場域曾真實發生鳥撞** 與表單真實目擊案例（如五色鳥撞窗死亡、鳳頭蒼鷹撞窗暈倒）。 |
| **【承】從迷思到科學** | `WindowSimulator.vue`<br>`MythQuizSection.vue` | 1. **🪟 貼內側 vs 貼外側反光透視模擬器**：互動式玻璃窗，切換「貼在內側」時反光遮蔽白點、切換「貼在外側」時 5×5cm 白點清晰浮現打破樹影倒影。<br>2. **🎯 2 題防窗殺迷思小測驗**：直接取材自表單 Q2（猛禽貼紙）與 Q3（施作側），答題後即時對比全台 99 位申請者的真實答錯率（揭示近 4 成民眾一開始都貼錯側）。<br>3. **5×5 cm 黃金法則圖解**：精煉說明 6mm 直徑、5×5cm 間距與預防 90% 以上窗殺的科學原理。 |
| **【轉】跨海響應的公民行動** | `ImpactStatsStrip.vue`<br>`InteractiveMapSection.vue`<br>`BeforeAfterPreview.vue` | 1. **雜誌極細線大數據條**：`99 處場域`｜`345 片窗貼`｜`248.4 m² 防護面積`｜`17 縣市含金馬`，附帶「校園佔比超過 60%」與「公文＋社群雙軌擴散」輕量視覺化長條。<br>2. **🗺️ Google Maps 互動策展地圖**：<br>   - 自訂低飽和雜誌風淺色地圖樣式。<br>   - 支援 **「📍 點位圖 / 🔥 熱度圖」** 雙模式切換（熱度圖採用自訂高效能 Canvas 2D Overlay，100% 避開 Google 3.65+ Deprecation 與手機 WebGL 報錯）。<br>   - **精選指標地標快速飛往膠囊**（故宮、淡水紅毛城、翡翠水庫、台大山地農場、日月潭向山、清境農場、烏山頭水庫、金門國家公園、馬祖東引國中小）。<br>   - **場域分類篩選器**（全部 / 校園 / 公有與生態地標 / 民間住宅）。<br>   - **Google 街景視窗（Street View Modal）**：點擊公有地標可開啟街景，頂部附帶引導語「*🔍 試著轉動街景，找找看這棟建築的高風險反光玻璃在哪裡？*」。<br>3. **🖼️ Before / After 改造實景區（反灰敬請期待版）**：保留對比展示框架，整體以低飽和反灰磨砂質感呈現並標註「**改造後（After）照片陸續回收中・敬請期待**」，未來照片回傳後可無縫切換為左右拖曳滑桿。 |
| **【合】一百個起點，無限的延伸** | `DiyCalculatorSection.vue`<br>`RescueAndFooter.vue` | 1. **📏 居家 DIY 5×5cm 窗戶貼紙估算器**：拉動窗戶寬度與高度滑桿，即時計算所需 5×5cm 點點貼數量與垂直防撞繩條數，並附上原圖的「窗貼使用 5 步驟」與擦擦筆／油漆筆替代方案。<br>2. **🚑 目擊鳥撞急救 3 步驟**（對應 Q4 宣導）與社群回報連結。<br>3. **共同主辦單位致謝頁尾**：高解析度「農業部林業及自然保育署」與「社團法人台北市野鳥學會」Logo 與專案版權資訊。 |

---

## 四、 手機瀏覽體驗（Mobile-First RWD）重點優化

1. **避免地圖綁架手機捲動**：Google Maps 啟用 `gestureHandling: 'cooperative'`（單指正常滑動網頁、雙指縮放拖曳地圖），絕不讓使用者在手機滑到地圖區時「卡住滑不下去」。
2. **橫向可滑動膠囊列**：地圖上方的「精選地標快速飛往」與「場域篩選」在手機端採單行橫向滑動（`overflow-x: auto` + 隱藏捲軸），不佔垂直版面高度。
3. **觸控目標尺寸與排版斷點**：所有互動按鈕（切換內外側、測驗選項、拉桿、街景關閉鈕）皆大於 `44×44px` 觸控友善尺寸；大數據條於手機端自動轉為 `2×2` 網格排版。
4. **Canvas 2D 熱度圖全端零報錯**：直接採用我們經驗證的 256 階高斯柔化 Canvas 2D 熱度圖，在 iOS Safari、Android Chrome 與 LINE 內建瀏覽器皆可流暢繪製。

---

## 五、 檔案目錄規劃

```text
D:\Jimmy\Project\birdFriendlyWindowVue\
├── implementation_plan.md          # 本實作計畫書
├── scripts/
│   ├── extract_assets.py           # 從原圖轉 RGB 並裁切鳥插畫與雙方 Logo
│   └── build_window_data.py        # 抓取 Google Sheet + Geocoding + 個資剝離 -> JSON
├── public/
│   ├── data/
│   │   └── window_data.json        # 去識別化 99 筆成果資料
│   └── images/
│       ├── bird-barbet.png         # 裁切去背之手繪五色鳥
│       ├── bird-raptor.png         # 裁切去背之手繪飛鳥
│       ├── logo-forest.png         # 農業部林業及自然保育署 Logo
│       └── logo-wbst.png           # 台北市野鳥學會 Logo
├── src/
│   ├── services/
│   │   └── dataService.js          # 資料讀取與篩選封裝層
│   ├── components/
│   │   ├── EditorialNav.vue
│   │   ├── HeroSection.vue
│   │   ├── ImpactStatsStrip.vue
│   │   ├── WindowSimulator.vue
│   │   ├── MythQuizSection.vue
│   │   ├── InteractiveMapSection.vue
│   │   ├── BeforeAfterPreview.vue
│   │   ├── DiyCalculatorSection.vue
│   │   └── RescueAndFooter.vue
│   ├── App.vue
│   ├── main.js
│   └── style.css                   # Editorial 色彩變數、字體與紙質感樣式
├── index.html
├── package.json
├── vite.config.js
└── .env                            # VITE_GOOGLE_MAPS_KEY
```

---

## 六、 驗證計畫

1. **資料與個資檢驗**：驗證 `window_data.json` 共 99 筆全部具備有效台灣／金門／馬祖經緯度，且**不包含任何 Email、電話或私人住宅門牌**。
2. **桌機與手機雙視角測試**：啟動 Vite Dev Server，檢查桌機寬螢幕與手機直向（375px / 390px）排版是否無破版、無橫向溢出。
3. **互動功能逐項測試**：
   * 內側／外側反光模擬切換流暢。
   * 2 題迷思測驗可正確顯示 99 人真實統計比例。
   * Google Maps 點位／熱度圖切換、場域篩選、指標地標飛往、公有地標街景視窗皆正常運作且 Console 零報錯。
   * DIY 估算器滑桿即時計算準確。
4. **正式打包驗證**：執行 `npm run build` 確認可順利產出靜態 `dist/` 部署檔。
