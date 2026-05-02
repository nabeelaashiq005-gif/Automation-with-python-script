import requests
from bs4 import BeautifulSoup
import csv
import os

# Commit: Added multi-element scraping and persistent history saving via Append Mode.

def start_scraping():
    """
    Automates the process of extracting web data and saving it to a persistent CSV file.
    """
    # Step 1: User inputs the URL to be scraped
    url = input("Enter the website URL to scrape (e.g., https://python.org): ")
    
    try:
        # Step 2: Request data from the website [cite: 47]
        print(f"Scraping data from {url}...")
        response = requests.get(url, timeout=10)
        response.raise_for_status() 
        
        # Step 3: Parse HTML content using BeautifulSoup
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # 4. Extract Page Title [cite: 45]
        title = soup.title.string if soup.title else "No Title Found"
        
        # 5. Extract Headings (h1, h2)
        headings = [h.get_text().strip() for h in soup.find_all(['h1', 'h2'])]
        top_headings = ", ".join(headings[:3]) if headings else "No Headings Found"
        
        # 6. Extract the first 5 Links
        links = [a['href'] for a in soup.find_all('a', href=True)][:5]
        sample_links = ", ".join(links) if links else "No Links Found"

        # 7. Check if history file exists to handle headers correctly [cite: 47]
        file_name = 'scraped_history.csv'
        file_exists = os.path.isfile(file_name)

        # 8. Save data to CSV using 'append' mode ('a') to keep past results [cite: 37, 47]
        with open(file_name, 'a', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            
            # Write header only if the file is being created for the first time
            if not file_exists:
                writer.writerow(["Website URL", "Page Title", "Top Headings", "Sample Links"])
            
            # Add new data entry to the next row
            writer.writerow([url, title, top_headings, sample_links])

        print(f"\n--- Scraping Report ---")
        print(f"Title: {title}")
        print(f"Headings Found: {len(headings)}")
        print(f"Success! Data has been added to '{file_name}' history.")

    except Exception as e:
        print(f"Error: Connection issues or invalid URL. Details: {e}")

if __name__ == "__main__":
    # Loop to allow scraping multiple URLs in one session
    while True:
        start_scraping()
        choice = input("\nDo you want to scrape another URL? (yes/no): ").lower()
        if choice != 'yes':
            print("Exiting... Good luck!")
            break