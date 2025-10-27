# 台股資訊查詢系統（python_stock_final）

## 專案簡介
這是一個以 Django 打造的台股資訊查詢平台，後端透過 `twstock` 取得即時與歷史股價資料，並以 Django REST Framework 提供 API。前端使用 Bootstrap、jQuery 與 Highcharts，支援桌機與行動版的響應式介面，使用者可以在網頁上查詢即時報價、歷史走勢與 KD 指標圖。

## 功能列表
- 即時頁面：以 Ajax 每五秒更新一次所選股票的即時資訊。
- 歷史頁面：提供 11 檔股票的日線 K 線與 KD 指標圖，支援日期區間篩選。
- REST API：`/api/realtime/<stock_sid>` 取得即時資料、`/api/history/<stock_sid>` 取得歷史日線。
- 後端工具程式：`stocks.utils.fetch_stock_sid_history` 可批次更新資料庫中的歷史資料。
- 靜態資源管理：整合 Django Compressor，自動壓縮 CSS/JS。

## 專案目錄
```text
python_stock_final/
|-- manage.py
|-- core/                # Django 專案設定
|   |-- settings.py
|   |-- urls.py
|-- pages/               # 前端頁面 app
|   |-- templates/
|       |-- home.html
|       |-- realtime.html
|       |-- history.html
|-- stocks/              # REST API 與資料庫 app
|   |-- models.py
|   |-- views.py
|   |-- utils.py
|   |-- urls.py
|-- templates/           # 共用版型
|   |-- base.html
|   |-- aside.html
|-- static/              # 前端靜態資源
|-- staticfiles/         # 已收集的靜態檔案（可重新產生）
|-- environment.yml      # Conda 環境定義（UTF-16 編碼）
|-- db.sqlite3           # 範例資料庫（含歷史股價）
```

## 系統需求
- Python 3.11（建議使用 Conda 管理環境）
- Node/JS 並非必須；前端靜態資源已內建於 `static/`
- 若需即時資料，啟動時請確保主機可以連線至 `twstock` 依賴的公開 API

## 建置與執行
1. **建立虛擬環境**
   - Conda 使用者可先將 `environment.yml` 轉為 UTF-8 後匯入：
     ```bash
     iconv -f UTF-16 -t UTF-8 environment.yml > environment-utf8.yml
     conda env create -f environment-utf8.yml
     conda activate b4cs000009_1122_final
     ```
   - 若偏好 `pip`，可在虛擬環境中手動安裝主要套件：
     ```bash
     python -m venv venv
     source venv/bin/activate  # Windows 請改用 venv\Scripts\activate
     pip install --upgrade pip
     pip install "Django==4.1" "djangorestframework==3.15.1" "django-compressor==4.4" \
                 "twstock==1.4.0" "fuzzywuzzy==0.18.0" "lxml==5.2.2" \
                 "requests==2.32.3" "beautifulsoup4==4.12.3" "rcssmin==1.1.1" \
                 "rjsmin==1.2.1"
     ```
     其他相依（`asgiref`, `sqlparse`, `charset-normalizer`, `urllib3` 等）會由 `pip` 自動安裝。

2. **資料庫與靜態檔案**
   - 專案已附帶 `db.sqlite3`，直接啟動即可使用；若要重新建立：
     ```bash
     python manage.py migrate
     ```
   - 更新自有靜態資源後，可重新收集與壓縮：
     ```bash
     python manage.py collectstatic
     python manage.py compress
     ```

3. **啟動開發伺服器**
   ```bash
   python manage.py runserver
   ```
   瀏覽器開啟 `http://127.0.0.1:8000/` 即可進入首頁。

## REST API
| Method | Path                            | 說明                     |
|--------|----------------------------------|--------------------------|
| GET    | `/api/realtime/<stock_sid>/`     | 取得單一股票即時資訊。   |
| GET    | `/api/history/<stock_sid>/`      | 取得單一股票所有歷史日線。支援查詢參數 `start_day`、`end_day`（`YYYY-MM-DD`）。|

**範例**
```bash
curl http://127.0.0.1:8000/api/realtime/2330/
curl "http://127.0.0.1:8000/api/history/2330/?start_day=2024-01-01&end_day=2024-03-31"
```

## 前端頁面與操作
- `/` 首頁：專案介紹與開發團隊資訊。
- `/realtime/` 即時資訊：在彈出視窗搜尋股票代碼後，系統每五秒自動更新報價。
- `/history/` 歷史走勢：直接點選股票按鈕即可載入燭台圖與 KD 線圖。

## 歷史資料更新
專案預設提供以下股票的歷史資料：`2303, 2317, 2330, 2353, 2357, 2367, 2881, 2882, 2884, 2891, 5289`。若要更新或新增資料，可啟動 Django Shell：
```bash
python manage.py shell
```
```python
from stocks import utils

# 更新既有股票
utils.fetch_stock_sid_history("2330")

# 新增其他股票歷史資料（同時記得在 settings.HISTORY_STOCK_SIDS 中加入代號）
utils.fetch_stock_sid_history("0050")
```
函式會自動從最後一筆資料的日期往後補齊。

## 靜態資源與壓縮
- `django-compressor` 會將 `templates/base.html` 中標記的 CSS/JS 壓縮成生產用檔案；若在開發中修改靜態內容，請執行一次 `python manage.py compress`。
- `staticfiles/` 目錄為 `collectstatic` 的輸出，必要時可以刪除後重新產生。

## 測試與除錯建議
- 執行自動化測試（若後續新增）：
  ```bash
  python manage.py test
  ```
- 即時頁面依賴外部 API，當外部服務暫時無法存取時，會於頁面上顯示錯誤提示並停止自動更新。
- 若要切換至正式部署，請調整 `core/settings.py` 中的 `DEBUG` 與 `ALLOWED_HOSTS`，並設定安全的 `SECRET_KEY`。

## 參考與感謝
- 資料來源：`twstock` (https://github.com/mlouielu/twstock)
- 前端套件：Bootstrap、jQuery、Highcharts
- 團隊成員資訊可於首頁查看（`pages/templates/home.html`）。

