# 🏀 NBA Top Player Grader

An interactive Streamlit web application that scrapes regular-season NBA player statistics from [Basketball-Reference.com](https://www.basketball-reference.com/) and ranks top-performing players by season and position using a custom composite grading formula.

## Features

* **Season & Position Filtering:** Analyze NBA regular seasons from **2000 to 2026**, filtering across all positions (`All`) or targeting specific roles (`PG`, `SG`, `SF`, `PF`, `C`).
* **Custom Composite Scoring:** Evaluates player impact by weighting box-score production, true shooting efficiency, turnovers, and net plus/minus.
* **Live Scraping Feedback:** Displays real-time progress bars, season-by-season status updates, and estimated remaining time during data collection.
* **Smart Caching & State Management:** Uses `@st.cache_data` and `st.session_state` to prevent redundant scraping when re-sorting tables or revisiting previously queried seasons.
* **Summary Highlights & Flexible Sorting:** Automatically identifies the most frequent top-performing player across your selected era and allows sorting results chronologically or by composite score.

## Scoring Formula

Player grades are calculated using the following weighted metric:

$$\text{Score} = 1.5(\text{PTS}) + 2(\text{AST}) + z(\text{TS\%}) - 3(\text{TOV}) + \text{STL} + 2(\text{BLK}) + \text{REB} + 0.5(\text{Net +/-})$$

* **PTS:** Points
* **AST:** Assists
* **$z(\text{TS\%})$:** Standardized True Shooting Percentage ($z$-score)
* **TOV:** Turnovers
* **STL:** Steals
* **BLK:** Blocks
* **REB:** Total Rebounds
* **Net +/-:** Net Plus/Minus

## Project Structure

```text
.
├── app.py                              # Main Streamlit dashboard application
├── basketball_analysis/
│   ├── __init__.py
│   └── basketball_functions.py         # Scraping and player_scores() grading logic
├── requirements.txt                    # Python dependencies
└── README.md
```

## Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone <your-repository-url>
   cd <your-repository-directory>
   ```

2. **Create and activate a virtual environment (recommended):**
   ```bash
   python -m venv venv
   source venv/bin/activate        # On macOS/Linux
   venv\Scripts\activate           # On Windows
   ```

3. **Install required packages:**
   ```bash
   pip install streamlit pandas
   ```
   *(Ensure any additional scraping dependencies used inside `basketball_analysis/basketball_functions.py`, such as `beautifulsoup4`, `requests`, or `lxml`, are also installed.)*

Follow the tutorial at [richhuang000.github.io](https://richhuang000.github.io/final_project/tutorial.html) to install the basketball_analysis package.

## Usage

1. **Start the Streamlit server:**
   ```bash
   streamlit run app.py
   ```
   *(Replace `app.py` with the filename of your Streamlit script if named differently.)*

2. **Configure your filters in the sidebar:**
   * Use the **Select year range** slider to pick your start and end seasons.
   * Choose a specific role from the **Select position** dropdown (or keep `All`).
   * Toggle **Run scraping and grading** on to fetch data and view the rankings.

3. **Explore the results:**
   * View the **Most frequent player name** card to see which player dominated your selected timeframe.
   * Use the radio buttons above the data table to sort results chronologically or by highest/lowest composite score.

## Authors & Data Attribution

* **Built by:** Rich Huang & Henri Ly
* **Data Source:** [Basketball-Reference.com](https://www.basketball-reference.com/)