# 🏙️ Dubai Property Market Analysis (2020–2024)

A data analysis project exploring Dubai real estate trends across 10 key areas — covering price per sqft growth, rental yields, transaction volumes, and area-by-area comparisons.

**Tools used:** Python · pandas · NumPy · matplotlib · seaborn

---

## 📊 Key Findings

| Metric | Result |
|--------|--------|
| Most expensive area | Palm Jumeirah (AED 3,937/sqft avg) |
| Best rental yield | Palm Jumeirah (7.46%) |
| Fastest price growth (2020→2024) | Dubai Silicon Oasis |
| Market growth 2022→2023 | **+13.0%** (sharpest YoY jump) |
| Total transactions analyzed | 2,000 |

---

## 📁 Project Structure

```
dubai-property-analysis/
│
├── dubai_properties.csv      # Dataset (2,000 transactions, 2020–2024)
├── generate_data.py          # Dataset generation script
├── analysis.py               # Full analysis + chart generation
├── charts/
│   ├── 01_price_trend.png         # Price/sqft trend over years
│   ├── 02_price_by_area.png       # Avg price by area (bar chart)
│   ├── 03_rental_yield.png        # Rental yield by area
│   ├── 04_transactions_by_type.png # Volume by property type & year
│   └── 05_heatmap.png             # Price heatmap: area × year
└── README.md
```

---

## 📈 Charts

### 1. Price Trend (2020–2024)
![Price Trend](charts/01_price_trend.png)

### 2. Average Price by Area
![Price by Area](charts/02_price_by_area.png)

### 3. Rental Yield by Area
![Rental Yield](charts/03_rental_yield.png)

### 4. Transaction Volume by Type & Year
![Transactions](charts/04_transactions_by_type.png)

### 5. Price Heatmap — Area × Year
![Heatmap](charts/05_heatmap.png)

---

## 🚀 How to Run

### 1. Clone the repo
```bash
git clone https://github.com/YOUR_USERNAME/dubai-property-analysis.git
cd dubai-property-analysis
```

### 2. Install dependencies
```bash
pip install pandas numpy matplotlib seaborn
```

### 3. Run the analysis
```bash
python analysis.py
```

Charts will be saved to the `charts/` folder. Key insights printed to terminal.

---

## 🧠 What This Project Covers

- **Data cleaning** — outlier removal, type conversion
- **Feature engineering** — rental income calculation, price buckets
- **Exploratory Data Analysis (EDA)** — group-by aggregations, trend analysis
- **Data visualization** — line charts, bar charts, heatmaps, horizontal bars
- **Insight extraction** — identifying top-performing areas and market trends

---

## 👤 Author

**Rehan Naufal Nalakath**  
B.S. Computer Science (AI) — University of West London, RAK  
[LinkedIn](https://linkedin.com/in/rehannaufal) · [GitHub](https://github.com/raenuu)
