import requests
from bs4 import BeautifulSoup

# Part 0: REQUEST
url  ="https://github.com/trending"

def request_github_trending(url):
    response = requests.get(url)
    response.raise_for_status() 
    return response.text
    
# Part 1: EXTRACT
def extract(page):

    soup = BeautifulSoup(page, 'html.parser')
    return soup.find_all('article', class_='Box-row')

request = request_github_trending(url)
repos = extract(request)

print(repos)

# Part 2: Transform
# ....


#  Part 3: Format
# .......
