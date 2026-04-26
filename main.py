"""
First, install the libraries used in the code with the command:
pip install requests beautifulsoup4

On Windows: If the command above doesn't work, try:
python -m pip install requests beautifulsoup4

No macOS/Linux: Dependendo da sua configuração, pode ser necessário usar pip3:
pip3 install requests beautifulsoup4
"""

import requests
from bs4 import BeautifulSoup


def print_secret_message_grid(url):
    """
    Retrieves data from a published Google Doc, parses the coordinates and characters,
    and prints a formatted grid.
    """
    try:
        # 1. Fetch the content from the URL
        response = requests.get(url)
        response.raise_for_status()

        # 2. Parse the HTML to find the table
        soup = BeautifulSoup(response.text, 'html.parser')
        table = soup.find('table')

        if not table:
            print("Error: Table not found in the document.")
            return

        point_data = []
        max_x = 0
        max_y = 0

        # 3. Iterate through table rows (skipping the header)
        rows = table.find_all('tr')
        for row in rows[1:]:
            cols = row.find_all('td')
            if len(cols) >= 3:
                # Expected format: Col 0: x-coordinate, Col 1: Character, Col 2: y-coordinate
                try:
                    x = int(cols[0].get_text().strip())
                    char = cols[1].get_text().strip()
                    y = int(cols[2].get_text().strip())

                    point_data.append((x, y, char))

                    # Update dimensions to define grid size
                    if x > max_x: max_x = x
                    if y > max_y: max_y = y
                except ValueError:
                    # Skip rows that don't contain valid numeric coordinates
                    continue

        # 4. Create the grid filled with blank spaces
        # Size is max_y + 1 (rows) by max_x + 1 (columns)
        grid = [[' ' for _ in range(max_x + 1)] for _ in range(max_y + 1)]

        # 5. Fill the grid with characters
        # Note: In Cartesian coordinates, y=0 is the bottom.
        # In text printing, the first line is the top.
        # We use (max_y - y) to orient the message correctly.
        for x, y, char in point_data:
            grid[max_y - y][x] = char

        # 6. Print the grid row by row
        for row in grid:
            print("".join(row))

    except Exception as e:
        print(f"An error occurred while processing the document: {e}")


# Example usage:
doc_url = 'https://docs.google.com/document/d/e/2PACX-1vSvM5gDlNvt7npYHhp_XfsJvuntUhq184By5xO_pA4b_gCWeXb6dM6ZxwN8rE6S4ghUsCj2VKR21oEP/pub'
print_secret_message_grid(doc_url)