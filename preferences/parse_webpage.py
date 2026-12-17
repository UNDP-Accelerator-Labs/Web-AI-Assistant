from bs4 import BeautifulSoup as soup
from requests import get

def main (url):
  p = get(url, "")
  t = p.text
  s = soup(t, "html.parser")
  try:
    b = s.body.get_text()
    ## Might need to chunk the body
    return b
  except:
    print('an error occurred while parsing the web page')
    return None

if __name__ == "__main__":
  c = main("https://www.aljazeera.com/news/2026/3/1/us-israel-attacks-on-iran-death-toll-and-injuries-live-tracker")
  print(c)
