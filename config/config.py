import os
from dotenv import load_dotenv

load_dotenv()

GOOGLE_API_KEY = os.getenv("GROQ_API_KEY")

PDF_PATH = "data/guidelines.pdf"
SCREENSHOTS_PATH = "screenshots"

OUTPUT_JSON = "output/discrepancies.json"
OUTPUT_REPORT = "output/report.md"
UI_DATA_JSON = "output/ui_data.json"