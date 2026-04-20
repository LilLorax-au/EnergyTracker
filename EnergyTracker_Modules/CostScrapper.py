import requests
from bs4 import *

URL: str = "https://www.finder.com.au/energy/electricity/average-cost-of-electricity"

def scrape_this(url: str = URL) -> float:
    kwh_cost: float = 0.0

    response = requests.get(url)

    if response.status_code != 200:
        raise Exception(f"Status Code: {response.status_code}")
    else:
        soup = BeautifulSoup(response.content, "html.parser")

    return kwh_cost

