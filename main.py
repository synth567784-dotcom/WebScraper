import requests
from bs4 import BeautifulSoup
import csv  # Import the csv module

url = "https://books.toscrape.com"
response = requests.get(url)

if response.status_code == 200:
    soup = BeautifulSoup(response.content, 'html.parser')
    books = soup.find_all('article', class_='product_pod')

    # 1. Create a list to store our data rows
    scraped_data = []

    for book in books:
        title = book.h3.a['title']
        price = book.find('p', class_='price_color').text
        
        # 2. Append each book as a list or dictionary
        scraped_data.append([title, price])

    # 3. Export to CSV
    # 'w' means write mode, newline='' prevents extra blank rows
    with open('books.csv', 'w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        
        # Write the header row
        writer.writerow(['Book Title', 'Price'])
        
        # Write the data rows
        writer.writerows(scraped_data)

    print("Data successfully exported to books.csv")
else:
    print(f"Failed to retrieve the website. Status code: {response.status_code}")
