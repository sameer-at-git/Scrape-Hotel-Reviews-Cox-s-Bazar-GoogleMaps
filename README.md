# Cox’s Bazar Hotel Scraper


![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white) ![Selenium](https://img.shields.io/badge/Selenium-Automation-success?logo=selenium&logoColor=white) ![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-purple?logo=pandas&logoColor=white) ![Google Maps](https://img.shields.io/badge/Google%20Maps-Scraper-red?logo=googlemaps&logoColor=white) ![CSV Export](https://img.shields.io/badge/Output-CSV%20Files-orange) ![License](https://img.shields.io/badge/License-MIT-lightgrey)

---


A fully automated web scraping script built with **Python** and **Selenium** to collect hotel details and reviews of **Cox’s Bazar** from **Google Maps**.
It extracts hotel names, ratings, contact numbers, URLs, and multiple customer reviews — saving them neatly in CSV files.

---

## Features

- Scrapes **Google Maps** for all 5-star hotels in Cox’s Bazar
- Extracts hotel details including:
- Name
- Rating
- Contact Number
- Google Maps URL
- Gathers up to **20 recent reviews** per hotel
- Saves results into:
- `hotels_details.csv`
- `hotels_reviews.csv`
- Skips already-scraped hotels for efficient re-runs
- Lightweight and extendable for other cities or queries

---

## Tech Stack

- **Language:** Python 3.x
- **Libraries:**
  - `selenium` – for browser automation
  - `pandas` – for data structuring and CSV export
  - `os`, `time` – for file management and control

---

## Setup & Installation

1. **Clone this repository**
```bash
   git clone https://github.com/sameer-at-git/coxs-bazar-hotel-scraper.git
   cd coxs-bazar-hotel-scraper
```   
2. **Install dependencies**
```bash
   pip install selenium pandas
```   
3. **Download ChromeDriver**

   - Go to [ChromeDriver Downloads](https://chromedriver.chromium.org/downloads)
   - Match the version to your Chrome browser
   - Place `chromedriver.exe` in the same folder as `scrape.py`
4. **Run the script**
```python
   python scrape.py
```   

---

## Output Files

| File Name              | Description                                      |
| ---------------------- | ------------------------------------------------ |
| `hotels_details.csv` | Contains hotel name, rating, phone, and URL      |
| `hotels_reviews.csv` | Contains hotel name and up to 20 scraped reviews |

---

## Customization

You can easily modify the search query to scrape other places or types of hotels.

In the script:
```python
queries = ["5 star hotels in Cox's Bazar"]
```

Change it to:
```python
queries = ["4 star hotels in Dhaka", "Beach resorts in Cox's Bazar"]
```

---

## Notes & Recommendations

- Be patient — Google Maps may throttle requests or load slowly.
- Avoid minimizing or closing the browser window during scraping.
- Use a **VPN** if Google temporarily limits your access.
- Collected data is for **educational and research** purposes only.

---

## Sample Output (Preview)

**`hotels_details.csv`**

| name                         | rating | phone            | url                     |
| ---------------------------- | ------ | ---------------- | ----------------------- |
| Sea Pearl Beach Resort & Spa | 4.3    | +880 1712-XXXXXX | https://goo.gl/maps/... |

**`hotels_reviews.csv`**

| name                         | review_1                | review_2                            | review_3            | ... |
| ---------------------------- | ----------------------- | ----------------------------------- | ------------------- | --- |
| Sea Pearl Beach Resort & Spa | “Amazing experience!” | “Clean rooms and friendly staff.” | “Bit overpriced.” | ... |

---

## Future Improvements

- Add **headless mode** for background execution
- Integrate **multi-threading** for faster scraping
- Implement **sentiment analysis** on collected reviews
- Support for other travel destinations

---

## License

This project is licensed under the **MIT License** - feel free to use and modify it for your own non-commercial projects.

---

## Author

**Sameer Sayed**
 Data & AI Enthusiast
*"Automate everything, learn continuously.”*
