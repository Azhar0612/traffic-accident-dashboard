# 🚗 Traffic Accident Analysis Dashboard

## 📌 Project Overview

This project is an advanced **Traffic Accident Analysis Dashboard** built using **Python, Flask, and Data Visualization techniques**.
It analyzes a large real-world dataset (~7.7 million records) to uncover patterns in road accidents.

The dashboard provides **interactive insights** such as accident trends, weather impact, and geographical hotspots.

---

## 🚀 Features

* 📊 **6 Interactive Charts**

  * Accidents by Hour
  * Accidents by Day
  * Weather Conditions Impact
  * Top States by Accidents
  * Temperature Analysis
  * Visibility Analysis

* 🎯 **Filters**

  * Filter by State
  * Filter by Day

* 📍 **Accident Hotspot Map**

  * Interactive map using Leaflet

* 📈 **KPI Cards**

  * Total Accidents
  * Average Severity
  * Top State

* ⚡ **Optimized Performance**

  * Handles large dataset efficiently
  * Fast loading using sampling and column selection

* 🎨 **Power BI–Style UI**

  * Dark theme
  * Grid layout
  * Clean and modern design

---

## 🛠️ Tech Stack

* **Frontend**

  * HTML, CSS
  * Chart.js
  * Leaflet.js

* **Backend**

  * Python
  * Flask

* **Data Processing**

  * Pandas

---

## 📁 Project Structure

```
task_4/
│
├── data/
│   └── accidents.csv
│
├── src/
│   ├── data_loader.py
│   └── preprocessing.py
│
├── static/
│   └── style.css
│
├── templates/
│   └── index.html
│
├── output/
│   └── charts/
│
├── app.py
├── main.py
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the repository

```
git clone <your-repo-link>
cd task_4
```

### 2️⃣ Install dependencies

```
pip install -r requirements.txt
```

### 3️⃣ Run the application

```
python app.py
```

### 4️⃣ Open in browser

```
http://127.0.0.1:5000
```

---

## 📊 Dataset

* Dataset: US Accidents Dataset
* Size: ~7.7 million rows
* Contains data like:

  * Time
  * Location
  * Weather
  * Severity

---

## ⚡ Performance Optimization

* Used `usecols` to load only required columns
* Limited rows using sampling (`nrows`)
* Reduced chart data size for faster rendering

---

## 📸 Dashboard Preview

* Interactive charts 📊
* Filters 🎯
* Map visualization 🌍
* KPI insights 📈

---

## 🔮 Future Enhancements

* 🤖 Machine Learning Prediction (Severity Prediction)
* 📊 More advanced filters (City, Weather)
* 🌐 Deployment (Render / Vercel)
* 🔐 User Authentication

---

## 💡 Conclusion

This project demonstrates:

* Data analysis on large datasets
* Interactive dashboard development
* Real-world problem solving

---

## 👨‍💻 Author

**Ajju**
Computer Science Engineering Student

---

## ⭐ If you like this project

Give it a ⭐ on GitHub!
