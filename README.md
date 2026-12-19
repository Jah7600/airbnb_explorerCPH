# Copenhagen Airbnb Explorer

## 1. Project Overview

Copenhagen Airbnb Explorer is an interactive data visualization project that explores Airbnb listings across Copenhagen.

The project aims to help tourists understand where and when they can find a suitable Airbnb stay by examining the geographical distribution of listings, property characteristics, host types, prices and availability.

### Research Question

**Where and when can tourists find the best Airbnb stay in Copenhagen?**

The project uses data analysis and interactive visualizations to explore Airbnb listings across Copenhagen's neighbourhoods.

## 2. Research Focus

The project is divided into two research areas:

### Hafsa – Where?

This part explores the geographical distribution and characteristics of Airbnb listings across Copenhagen.

Key analyses:
- Number of Airbnb listings in each neighbourhood.
- Geographical distribution of listings using an interactive map.
- Room types across neighbourhoods.
- Host types across neighbourhoods.
- Distribution of property types.

### Shaima – When?

This part explores how Airbnb prices and availability vary over time and across neighbourhoods.

Key analyses:
- Accommodation availably on a weekly basis throughout the year.
- Discover lowest and highest prices using advertised prices.
- Neighbourhood availability comparsion.
- Difference in price analysis between areas and times.
- Heatmap analysis: detemine optimal neighbourhood/ travel period combination.
- Recommendations: tailored suggestions for 5 types of travellers


## 3. Technologies Used

The project uses the following technologies:

- **Python** – Main programming language.
- **Pandas** – Data cleaning, processing and analysis.
- **NumPy** – Numerical operations.
- **Plotly Express** – Interactive visualizations.
- **Dash** – Interactive web dashboard.
- **Dash Bootstrap Components** – Dashboard styling.
- **Scikit-learn** – Data preprocessing and optional analytical techniques.
- **Jupyter Notebook** – Exploratory data analysis.

## 4. Project Structure

```text
airbnb_explorer/
│
├── .venv/
│
├── data/
│   ├── raw/
│   │   ├── listings.csv.gz
│   │   ├── calendar.csv.gz
│   │   ├── neighbourhoods.csv
│   │   └── neighbourhoods.geojson
│   │
│   └── cleaned_data/
│       ├── listings_clean.csv
│       └── calendar_clean.csv
        └── weekly_data.csv
        └── weekly_scores.csv
│
├── src/
│   ├── rq_analysis_where.py
│   └── rq_analysis_when.py
│
├── app.py
├── requirements.txt
├── README.md
└── preprocessing_where.ipynb
└── preprocessing_when.ipynb
```

### Folder and File Description

| File / Folder | Purpose |
|---|---|
| `data/raw/` | Original datasets, kept unchanged. |
| `data/cleaned_data/` | Cleaned and processed datasets. |
| `rq_analysis_where.py` | Analysis and visualizations for the geographical research question. |
| `rq_analysis_when.py` | Analysis and visualizations for the temporal research question. |
| `app.py` | Main Dash application combining both research areas. |
| `preprocessing_where.ipynb` | Data inspection and cleaning experiments. |Reusable data cleaning and processing functions 
| `preprocessing_when.ipynb` | Weekly price availability analysis. |Score validation and visualisation. |Preprocessed datasets for travel recommendations and interactive visualisations. | 
| `requirements.txt` | Project dependencies. |


## 8. Installation and Setup

### Step 1: Clone or download the project

Open the project folder in Visual Studio Code.

### Step 2: Create a virtual environment

```bash
python -m venv .venv
```

### Step 3: Activate the virtual environment

**Windows PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
```

### Step 4: Install dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 5: Register the Jupyter kernel

```bash
python -m ipykernel install --user --name airbnb_explorer --display-name "Python (Airbnb Explorer)"
```

### Step 6: Download the datasets

This project uses Copenhagen datasets from Inside Airbnb, collected on 25 September 2026. Download the following datasets:

- [listings.csv.gz](https://data.insideairbnb.com/denmark/hovedstaden/copenhagen/2026-09-25/data/listings.csv.gz)
- [calendar.csv.gz](https://data.insideairbnb.com/denmark/hovedstaden/copenhagen/2026-09-25/data/calendar.csv.gz)
- [neighbourhoods.csv](https://data.insideairbnb.com/denmark/hovedstaden/copenhagen/2026-09-25/visualisations/neighbourhoods.csv)
- [neighbourhoods.geojson](https://data.insideairbnb.com/denmark/hovedstaden/copenhagen/2026-09-25/visualisations/neighbourhoods.geojson)

Create the `data/raw/` folder and save all four files in it. Do NOT change their filenames or extract the compressed files.

### Step 7: Run data preprocessing

Create the data/cleaned_data folder and run the following notebooks in order:

1. preprocessing_where.ipynb
2. preprocessing_when.ipynb


## 9. Running the Dashboard

Make sure the virtual environment is activated.

From the main project directory, run:

```bash
python app.py
```

Open the following address in your browser:

```text
http://127.0.0.1:8051/
```

The dashboard displays the Airbnb visualizations in an interactive web interface.

To stop the application, press `Ctrl + C` in the terminal.

## 10. Team Members

- **Hafsa:** Geographical analysis and visualizations (Where?).
- **Shaima:** Temporal, price, availability, and recommendations analysis (When?).

---

## Project Goal

The final goal is to develop an interactive dashboard that combines geographical and temporal Airbnb analysis to help tourists explore accommodation options across Copenhagen.
