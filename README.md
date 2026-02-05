# Mental Health Trends Analytics Dashboard

An interactive Python dashboard analyzing mental health survey data using Dash, Plotly, Pandas, and TextBlob.  
This project explores demographic, organizational, and sentiment trends related to mental health in the workplace — inspired by AI for Good hackathon themes.

---

## Project Overview

The Mental Health Trends Analytics Dashboard visualizes key patterns from workplace mental health survey data.  
It highlights relationships between:
- Employee demographics and mental health awareness
- Company support policies and stress interference
- Family history and benefits availability
- Public sentiment toward workplace mental well-being

---

## Features

- **Interactive Filtering**
  - Filter by gender, sentiment, and age range  
- **Dynamic Visualizations**
  - Gender distribution and workplace stress comparison  
  - Company support vs. family history correlation  
  - Sentiment distribution overview  
- **Word Cloud Generation**
  - Highlights frequently used terms in qualitative responses  
- **Responsive Dashboard**
  - Built with Plotly Dash for a seamless, browser-based experience  

---

## Tech Stack

| Component | Technology Used |
|------------|------------------|
| Programming Language | Python 3 |
| Data Processing | Pandas, NumPy |
| Visualization | Plotly Express, Dash |
| NLP / Sentiment | TextBlob |
| Word Cloud | WordCloud |
| Data Source | Mental Health in Tech Survey (OSMI) |

---

## Installation and Setup

### 1. Clone this Repository
```bash
git clone https://github.com/<your-username>/mental-health-dashboard.git
cd mental-health-dashboard
```

### 2. Install Dependencies Manually
Install the required libraries:
```bash
pip install dash plotly pandas numpy textblob wordcloud
```

### 3. Run the Dashboard
```bash
python mental_health_dashboard.py
```

### 4. Open in Browser
Navigate to:
```
http://127.0.0.1:8050/
```

---

## Example Insights

- Most respondents fall in the 25–35 age range, with higher stress correlation among mid-level professionals.  
- Companies that offer mental health benefits tend to show lower reported stress interference.  
- General sentiment across responses remains neutral to positive, emphasizing awareness but indicating room for support improvement.

---

## Project Structure

```
mental-health-dashboard/
│
├── mental_health_dashboard.py              # Main dashboard application
├── mental-heath-in-tech-2016_20161114.csv  # Dataset used for analysis
└── README.md                               # Project documentation
```

---

## Acknowledgment

Dataset source:  
Mental Health in Tech Survey (OSMI 2016) – Available on Kaggle

---

## License

This project is licensed under the MIT License — free to use and modify for educational and research purposes.

