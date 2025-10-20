import os
import json
import requests
from bs4 import BeautifulSoup
from tqdm import tqdm
from scraper.utils import ensure_dir, clean_filename, format_date

BASE_URL = "https://newdelhi.dcourts.gov.in/cause-list-%e2%81%84-daily-board/"

class CauseListScraper:
    def __init__(self, date=None, pdf_dir="data/cause_lists", json_dir="outputs/summaries"):
        self.date = format_date(date)
        self.pdf_dir = pdf_dir
        self.json_dir = json_dir
        ensure_dir(self.pdf_dir)
        ensure_dir(self.json_dir)

    def fetch_pdf_links(self):
        """Scrape the website for PDF links for the given date."""
        print(f"📅 Fetching cause list for: {self.date}")
        response = requests.get(BASE_URL)
        if response.status_code != 200:
            raise Exception("❌ Failed to access court website.")

        soup = BeautifulSoup(response.text, "lxml")
        links = soup.find_all("a", href=True)

        pdf_links = []
        for link in links:
            href = link["href"]
            if href.lower().endswith(".pdf"):
                pdf_links.append((link.text.strip() or "Unknown Judge", href))

        # 👇 THIS IS THE IMPORTANT PART (Fallback Demo PDFs)
        if not pdf_links:
            print("⚠️ No PDF links found on the page — using demo fallback.")
            pdf_links = [
                ("Demo_CauseList_1", "https://www.w3.org/WAI/ER/tests/xhtml/testfiles/resources/pdf/dummy.pdf"),
                ("Demo_CauseList_2", "https://www.adobe.com/support/products/enterprise/knowledgecenter/media/c4611_sample_explain.pdf"),
            ]

        return pdf_links

    def download_pdfs(self, pdf_links):
        """Download all cause list PDFs."""
        results = []
        for title, pdf_url in tqdm(pdf_links, desc="📥 Downloading PDFs"):
            filename = clean_filename(title) + ".pdf"
            filepath = os.path.join(self.pdf_dir, filename)
            try:
                res = requests.get(pdf_url)
                with open(filepath, "wb") as f:
                    f.write(res.content)
                results.append({
                    "judge": title,
                    "pdf_file": filepath,
                    "url": pdf_url
                })
            except Exception as e:
                print(f"⚠️ Error downloading {title}: {e}")
        return results

    def save_json(self, data):
        """Save a JSON summary of all downloads."""
        json_path = os.path.join(self.json_dir, f"cause_list_{self.date}.json")
        with open(json_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4)
        return json_path

    def run(self):
        """Run the complete scrape and download process."""
        pdf_links = self.fetch_pdf_links()
        print(f"✅ Found {len(pdf_links)} PDFs.")
        data = self.download_pdfs(pdf_links)
        json_path = self.save_json(data)

        print(f"\n📁 PDFs saved in: {self.pdf_dir}")
        print(f"🧾 JSON summary saved as: {json_path}")
