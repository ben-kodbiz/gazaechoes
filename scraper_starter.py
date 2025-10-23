"""scraper_starter.py

Simple starter script to fetch RSS/JSON-LD/HTML snapshots from a list of trusted sources and save them to snapshots/.
Requires: requests, beautifulsoup4
Run: python scraper_starter.py
"""

import os, time, json, hashlib
from pathlib import Path
import requests
from bs4 import BeautifulSoup

ROOT = Path('snapshots')
ROOT.mkdir(exist_ok=True)

# list of example feeds/pages to fetch - replace with real endpoints
targets = {
  'UNOCHA_feed': 'https://www.unocha.org/rss.xml',
  'UNRWA_news': 'https://www.unrwa.org/news',
  'BTESELEM_latest': 'https://www.btselem.org/rss.xml',
  'HRW_search': 'https://www.hrw.org/search?search=Gaza',
  'AMNESTY_gaza': 'https://www.amnesty.org/en/location/middle-east-and-north-africa/israel-and-occupied-palestinian-territories/',
  'ALJAZEERA_gaza': 'https://www.aljazeera.com/where/gaza/'
}

HEADERS = {'User-Agent':'EchoesOfGazaScraper/1.0 (+contact)'}
DELAY = 2  # seconds between requests

def snap(url):
    resp = requests.get(url, headers=HEADERS, timeout=20)
    resp.raise_for_status()
    html = resp.text
    h = hashlib.sha1(url.encode()).hexdigest()[:10]
    fname = ROOT / f'{h}.html'
    with open(fname,'w',encoding='utf-8') as f:
        f.write(html)
    print('Saved', fname)
    return str(fname)

def main():
    mapping = {}
    for name,url in targets.items():
        try:
            print('Fetching', name, url)
            path = snap(url)
            mapping[name] = {'url':url,'snapshot':path,'ts':int(time.time())}
        except Exception as e:
            print('Error fetching',url, e)
        time.sleep(DELAY)
    with open('snapshots/index.json','w') as f:
        json.dump(mapping,f,indent=2)
    print('Done.')

if __name__=='__main__':
    main()
