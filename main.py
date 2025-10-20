import argparse
from datetime import datetime, timedelta
from scraper.causelist_scraper import CauseListScraper

def main():
    parser = argparse.ArgumentParser(description="Court Cause List Scraper")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--today", action="store_true", help="Scrape today's cause list")
    group.add_argument("--tomorrow", action="store_true", help="Scrape tomorrow's cause list")
    parser.add_argument("--date", type=str, help="Scrape cause list for a specific date (YYYY-MM-DD)")

    args = parser.parse_args()

    # Determine which date to scrape
    if args.today:
        date_str = datetime.today().strftime("%Y-%m-%d")
    elif args.tomorrow:
        date_str = (datetime.today() + timedelta(days=1)).strftime("%Y-%m-%d")
    elif args.date:
        date_str = args.date
    else:
        date_str = datetime.today().strftime("%Y-%m-%d")  # default today

    # Run scraper
    scraper = CauseListScraper(date=date_str)
    scraper.run()

if __name__ == "__main__":
    main()
