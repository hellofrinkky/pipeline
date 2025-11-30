# 🎬 Movies Data Pipeline Project

## 👥 สมาชิกกลุ่ม
- นาย ทิษณุ สุกพิทักษ์ (1660903954)
- นาย สุวัฒน์ แกนจันทร์ (1660904291)
- นาย ณัฐพัชร์ เจริญรัตนประทุม (1660902840)

## 📊 Dataset Information
- **ชื่อ**: Comprehensive Films Dataset for Analysis
- **แหล่งที่มา**: [Kaggle](https://www.kaggle.com/datasets/emanfatima2025/comprehensive-films-dataset-for-analysis)
- **ขนาด**: 151.34 MB, 999,999 แถว, 17 คอลัมน์
- **รูปแบบ**: CSV

### คอลัมน์ข้อมูล
- MovieID, Title, Genre, ReleaseYear, ReleaseDate
- Country, Director, LeadActor
- BudgetUSD, US_BoxOfficeUSD, Global_BoxOfficeUSD
- Opening_Day_SalesUSD, One_Week_SalesUSD
- IMDbRating, RottenTomatoesScore
- NumVotesIMDb, NumVotesRT

## 🎯 Business Questions
1. **รายได้ของภาพยนตร์**: ภาพยนตร์แนวใดมีรายได้เฉลี่ยสูงที่สุด?
2. **ปัจจัยที่มีผลต่อรายได้**: คะแนน, งบประมาณ, หรือปีที่ฉายมีผลอย่างไร?
3. **คุณภาพของภาพยนตร์**: แนวหรือประเทศใดได้คะแนนเฉลี่ยสูงสุด?
4. **แนวโน้มอุตสาหกรรม**: รายได้รวมมีแนวโน้มเพิ่มขึ้นหรือลดลง?
5. **ผู้กำกับและนักแสดง**: ใครสร้างภาพยนตร์ที่ทำรายได้สูงสุด?

## 🏗️ Architecture
```
Kaggle Dataset (CSV)
    ↓
[ingest.py] → PostgreSQL (raw_data.movies)
    ↓
[transform.py] → PostgreSQL (production.*)
    ↓
[publish.py] → Google Sheets
    ↓
Looker Studio Dashboard
```

## 🛠️ Tech Stack
- **Database**: PostgreSQL 15 (Docker)
- **ETL**: Python (pandas, sqlalchemy)
- **Cloud Storage**: Google Sheets (gspread)
- **Visualization**: Looker Studio

## 📋 Prerequisites
- Docker Desktop
- Python 3.8+
- Google Cloud Service Account

## 🚀 Setup Instructions

### 1. Clone Repository
```bash
git clone <repository-url>
cd pipeline
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Start PostgreSQL
```bash
docker-compose up -d
```

### 4. Download Dataset
1. ไปที่ [Kaggle Dataset](https://www.kaggle.com/datasets/emanfatima2025/comprehensive-films-dataset-for-analysis)
2. ดาวน์โหลดไฟล์ CSV
3. เปลี่ยนชื่อเป็น `movies.csv` และวางในโฟลเดอร์โปรเจค

### 5. Setup Google Sheets API

#### 5.1 สร้าง Service Account
1. ไปที่ [Google Cloud Console](https://console.cloud.google.com/)
2. สร้าง Project ใหม่
3. เปิดใช้งาน Google Sheets API
4. ไปที่ IAM & Admin → Service Accounts
5. สร้าง Service Account ใหม่
6. สร้าง Key (JSON) และดาวน์โหลด
7. เปลี่ยนชื่อไฟล์เป็น `credentials.json` และวางในโฟลเดอร์โปรเจค

#### 5.2 สร้าง Google Sheets
1. สร้าง Google Sheets ใหม่ชื่อ "Movies Dashboard Data"
2. แชร์ให้กับ Service Account Email (จากไฟล์ credentials.json)
3. ให้สิทธิ์ Editor

### 6. Run Pipeline
```bash
python run_pipeline.py
```

## 📁 Project Structure
```
pipeline/
├── docker-compose.yml      # PostgreSQL configuration
├── requirements.txt        # Python dependencies
├── .gitignore             # Git ignore file
├── credentials.json       # Google API credentials (DO NOT COMMIT)
├── movies.csv             # Dataset file (DO NOT COMMIT)
├── ingest.py              # Data ingestion script
├── transform.py           # Data transformation script
├── publish.py             # Google Sheets export script
├── run_pipeline.py        # Main pipeline orchestrator
└── README.md              # This file
```

## 🔄 Pipeline Steps

### Step 1: Ingest (ingest.py)
- อ่านไฟล์ CSV
- สร้าง schema `raw_data`
- โหลดข้อมูลเข้า `raw_data.movies`

### Step 2: Transform (transform.py)
- อ่านข้อมูลจาก `raw_data.movies`
- ทำความสะอาดข้อมูล (handle missing values, data types)
- Feature Engineering (Profit, ROI, Is_Profitable)
- สร้างตารางสรุป:
  - `production.movies_clean` - ข้อมูลหลักที่สะอาด
  - `production.genre_revenue` - รายได้ตามแนว
  - `production.yearly_trends` - แนวโน้มรายปี
  - `production.top_directors` - ผู้กำกับยอดนิยม
  - `production.country_ratings` - คะแนนตามประเทศ

### Step 3: Publish (publish.py)
- อ่านข้อมูลจาก `production.*`
- Export ไปยัง Google Sheets (แต่ละตารางเป็น worksheet)
- จำกัดที่ 50,000 แถวต่อ worksheet

## 📊 Dashboard
- **Platform**: Looker Studio
- **Data Source**: Google Sheets
- **Link**: [Dashboard URL]

### Visualizations
1. รายได้เฉลี่ยตามแนวภาพยนตร์ (Bar Chart)
2. แนวโน้มรายได้รายปี (Line Chart)
3. Top 10 ผู้กำกับ (Table)
4. คะแนนเฉลี่ยตามประเทศ (Geo Map)
5. ความสัมพันธ์ระหว่างงบประมาณและรายได้ (Scatter Plot)

## 🔧 Troubleshooting

### PostgreSQL Connection Error
```bash
# ตรวจสอบว่า Docker container ทำงาน
docker ps

# Restart container
docker-compose restart
```

### Google Sheets API Error
- ตรวจสอบว่า credentials.json อยู่ในโฟลเดอร์
- ตรวจสอบว่าแชร์ Google Sheets ให้ Service Account แล้ว
- ตรวจสอบว่าเปิดใช้งาน Google Sheets API แล้ว

### Data Too Large
- ลดจำนวนแถวใน publish.py (ปรับค่า 50000)
- หรือสร้าง sample dataset

## 📝 Notes
- **ห้าม commit** ไฟล์ `credentials.json` และ `movies.csv`
- ไฟล์เหล่านี้อยู่ใน `.gitignore` แล้ว
- ข้อมูลใน PostgreSQL จะถูกเก็บใน `postgres_data/` (ไม่ commit)

## 🎓 Learning Outcomes
- Data Engineering Pipeline
- ETL Process
- Docker & PostgreSQL
- Google Cloud APIs
- Data Visualization with Looker Studio

## 📅 Presentation Date
29 พฤศจิกายน 2568

---
Made with ❤️ by Team Movies Analytics
