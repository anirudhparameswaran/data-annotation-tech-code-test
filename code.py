import pandas as pd
import requests
import io
from bs4 import BeautifulSoup

def print_grid(url):
    
    response = requests.get(url)

    tables = pd.read_html(io.StringIO(response.text))
    df = tables[0]

    df.columns = df.iloc[0]
    df = df[1:].reset_index(drop=True)

    df['x-coordinate'] = pd.to_numeric(df['x-coordinate'])
    df['y-coordinate'] = pd.to_numeric(df['y-coordinate'])

    max_x = df['x-coordinate'].max()
    max_y = df['y-coordinate'].max()

    grid = [[' ' for _ in range(max_x + 1)] for _ in range(max_y + 1)]

    for _, row in df.iterrows():
        x = int(row['x-coordinate'])
        y = int(row['y-coordinate'])
        char = row['Character']
        grid[y][x] = char

    for row in reversed(grid):
        print("".join(row))

url = 'https://docs.google.com/document/d/e/2PACX-1vSvM5gDlNvt7npYHhp_XfsJvuntUhq184By5xO_pA4b_gCWeXb6dM6ZxwN8rE6S4ghUsCj2VKR21oEP/pub'

print_grid(url)