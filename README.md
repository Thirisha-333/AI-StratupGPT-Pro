# 🚀 StartupGPT Pro Dashboard

A Flask web app that generates a startup idea and a full analysis report from a few inputs. It includes SWOT analysis, success probability, revenue forecast, and AI-style recommendations. Every result is saved to a SQLite database and can be exported as a PDF.

> **Note:** The scores and insights are randomly generated for demonstration. They are not based on real market data or a trained ML model.

## ✨ Features

- **Startup idea generator**: builds an idea from your chosen industry
- **Market gap analysis**: highlights a possible gap in the market
- **SWOT analysis**: strengths, weaknesses, opportunities and threats
- **Success probability**: shown with a pie chart (Matplotlib)
- **Startup health score**: shown with a progress bar
- **Revenue forecast**: Year 1, Year 3 and Year 5 projections (in ₹ Lakhs)
- **Startup collision detector**: a similarity score against existing startups
- **Failure simulation**: the most likely reason the startup could fail
- **Hidden opportunity**: an underserved target market
- **Overall score and grade**: 🔥 High Potential / ✅ Good / ⚠ Needs Improvement
- **Recommendations**: rule-based suggestions using your budget and team size
- **History page**: all generated startups stored in SQLite
- **PDF export**: download the latest report using ReportLab

## 🛠️ Tech Stack

| Layer     | Technology                |
|-----------|---------------------------|
| Backend   | Python, Flask             |
| Database  | SQLite                    |
| Charts    | Matplotlib                |
| PDF       | ReportLab                 |
| Frontend  | HTML, CSS                 |

## 📁 Project Structure

```
startupgpt/
│
├── app.py
├── startup.db            # auto-created on first run
├── startup_report.pdf    # generated on PDF download
├── requirements.txt
│
├── templates/
│   ├── index.html        # input form
│   ├── result.html       # analysis results
│   └── reports.html      # saved history
│
└── static/
    ├── style.css
    └── chart.png         # generated on each analysis
```

## ⚙️ Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/<your-username>/startupgpt.git
   cd startupgpt
   ```

2. **(Optional) Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate      # Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install flask matplotlib reportlab
   ```

4. **Make sure the `static/` and `templates/` folders exist** and contain the files shown above.

5. **Run the app**
   ```bash
   python app.py
   ```

6. Open **http://127.0.0.1:5000** in your browser.

## 🚀 Usage

1. Enter your **Industry**, **Interest Area**, **Budget** and **Team Size**.
2. Click **Generate Startup**.
3. View the full analysis on the results page.
4. Open **View Saved Reports** to see past results.
5. Click **Download PDF Report** to export the latest analysis.

## 🔗 Routes

| Route           | Method | Description                          |
|-----------------|--------|--------------------------------------|
| `/`             | GET    | Home page with input form            |
| `/generate`     | POST   | Generates and saves a startup report |
| `/reports`      | GET    | Shows all saved startups             |
| `/download_pdf` | GET    | Downloads the latest report as PDF   |

## 🗄️ Database Schema

Table: `startups`

| Column     | Type    | Description                  |
|------------|---------|------------------------------|
| `id`       | INTEGER | Primary key (auto-increment) |
| `industry` | TEXT    | Industry entered by the user |
| `idea`     | TEXT    | Generated startup idea       |
| `success`  | INTEGER | Success probability (%)      |
| `health`   | INTEGER | Health score (0–100)         |
| `revenue`  | INTEGER | Revenue forecast (Lakhs)     |
| `score`    | REAL    | Overall startup score        |

## 📸 Screenshots

_Add screenshots of the input form, results page and PDF report here._

## 🔮 Future Improvements

- Replace random values with a real ML or LLM-based analysis
- Use the **Interest Area** input in idea generation
- Add user authentication and per-user history
- Generate per-user charts and PDFs so concurrent users don't overwrite each other's files
- Deploy to Render, Railway or PythonAnywhere

## 👤 Author
** S THIRISHA
from ,
B.Tech ,Artificial Intelligence and Data Science dept

**Your Name**
GitHub: [@your-username](https://github.com/your-username)
