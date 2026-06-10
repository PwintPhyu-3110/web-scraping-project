# web-scraping-project
Final Capstone project
Here is a clean, professional, and well-structured `README.md` for your web scraping project.

---

# Smartphone Data Scraper

A Python-based web scraper that automatically extracts smartphone names and prices from the AnyCall Mobile Myanmar website and exports the collected data into an Excel spreadsheet.

## Features

* **Dynamic Pagination:** Automatically detects the total number of pages to scrape so you don't have to hardcode the page count.
* **Data Cleaning:** Cleans and formats raw price strings into clean integers (removing currency symbols like "Ks", commas, and periods).
* **Progress Tracking:** Utilizes `tqdm` to display a real-time progress bar in the terminal during the scraping process.
* **Excel Export:** Saves the structured final dataset directly into a `.xlsx` file.

---

## Prerequisites

Make sure you have Python installed on your system. This project relies on the following external libraries:

* `requests` - For sending HTTP requests to the website.
* `beautifulsoup4` - For parsing the HTML content.
* `html5lib` - As the HTML parser for BeautifulSoup.
* `pandas` - For structuring the data into a DataFrame and exporting to Excel.
* `openpyxl` - Required by Pandas to write Excel files.
* `tqdm` - For the visual progress bar.

---

## Installation

1. **Clone or download** this repository to your local machine.
2. Open your terminal or command prompt and install the required dependencies using `pip`:

```bash
pip install requests beautifulsoup4 html5lib pandas openpyxl tqdm

```

---

## Usage

Simply run the Python script from your terminal:

```bash
python scraper.py

```

### How It Works:

1. **Fetch Pages:** The script hits the main URL to find the pagination component and compiles a list of all sub-page URLs.
2. **Scrape Content:** It loops through each page, isolating individual product blocks (`div.product-element-bottom`).
3. **Parse Data:** It extracts the text for the **Product Name** and processes the **Price** through a cleaning pipeline to handle discounts and formatting variations.
4. **Save Output:** The data is compiled into a table and saved to the root directory as `FinalData.xlsx`.

---

## Project Structure

```text
├── scraper.py          # The main Python scraping script
└── FinalData.xlsx      # Generated output file containing the scraped data

```

## Dataset Sample Output

The exported `FinalData.xlsx` will contain the following columns:

| Product Name | Price |
| --- | --- |
| Xiaomi Redmi Note 13 | 650000 |
| iPhone 15 Pro Max | 4200000 |

---

## License

This project is for educational purposes. Always review the target website's `robots.txt` file and Terms of Service before running web scrapers commercially.
