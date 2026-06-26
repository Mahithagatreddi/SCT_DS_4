# SkillCraft Technology - Data Science Internship

# Task 4: Traffic Accident Data Analysis

## Objective

Analyze the US Accidents dataset to identify patterns related to road conditions, weather, and time of day. Visualize accident hotspots and contributing factors using Python.

---

## Dataset

**Dataset:** US Accidents (2016 - 2023)

Download from:
https://www.kaggle.com/datasets/sobhanmoosavi/us-accidents

Place the dataset inside:

```
data/
    US_Accidents_March23.csv
```

---

## Project Structure

```
SCT_DS_4/
│
├── data/
│   └── US_Accidents_March23.csv
│
├── images/
│   ├── severity_distribution.png
│   ├── weather_condition.png
│   ├── accidents_by_hour.png
│   ├── accidents_by_day.png
│   ├── temperature_distribution.png
│   ├── visibility_distribution.png
│   ├── top_states.png
│   └── accident_hotspots.html
│
├── traffic_analysis.py
├── README.md
└── requirements.txt
```

---

## Libraries Used

- Pandas
- Matplotlib
- Seaborn
- Folium

---

## Features

- Data Cleaning
- Missing Value Analysis
- Accident Severity Analysis
- Weather Condition Analysis
- Hour-wise Accident Analysis
- Day-wise Accident Analysis
- Temperature Distribution
- Visibility Distribution
- Top States with Highest Accidents
- Interactive Accident Hotspot Map

---

## Generated Visualizations

1. Accident Severity Distribution
2. Top Weather Conditions
3. Accidents by Hour
4. Accidents by Day
5. Temperature Distribution
6. Visibility Distribution
7. Top 10 States with Highest Accidents
8. Interactive Accident Hotspot Map

---

## How to Run

Install dependencies

```bash
pip install -r requirements.txt
```

Run the project

```bash
python traffic_analysis.py
```

---

## Output

All generated charts are saved inside the **images/** folder.

The hotspot map is saved as:

```
images/accident_hotspots.html
```

Open the HTML file in any web browser to explore the interactive accident hotspot map.

---

## Key Insights

- Accident severity distribution across reported incidents.
- Most common weather conditions during accidents.
- Peak accident hours during the day.
- Accident frequency across weekdays.
- Temperature and visibility trends.
- States with the highest number of accidents.
- Geographic visualization of accident hotspots.

---

## Author

**Mahitha Gatreddi**

SkillCraft Technology Data Science Internship