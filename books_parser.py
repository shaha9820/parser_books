import requests
import lxml 
from bs4 import BeautifulSoup as bs
import json
import os
from pathlib import Path
url = 'https://books.toscrape.com/index.html'
img_ulr = 'https://books.toscrape.com/'
html = requests.get(url).content 
soup = bs(html,'lxml')
os.makedirs('book_parser', exist_ok= True)
categories_div = soup.find('div', class_ = 'side_categories')

for name in categories_div.find_all('li')[1:]:

    a = name.find('a')
    name = a.text.strip()
    link = a.get('href')
    data = []
    cat_url = 'https://books.toscrape.com/'+link
    cat_html = requests.get(cat_url).content 
    soup = bs(cat_html,'lxml')
    ithems = soup.find_all('li',class_='col-xs-6 col-sm-4 col-md-3 col-lg-3')

    for ithem in ithems:

        title = ithem.find('img').get('alt')
        price = ithem.find('p', class_ = 'price_color').text
        in_stock = ithem.find('p', class_ = 'instock availability').text.strip()
        img = img_ulr + ithem.find('img').get('src').replace('../','')
        data.append({'title':title,
                    'price':price,
                    'in_stock':in_stock,
                    'img':img
                    })
        
    file_name = name
    file_path = f"book_parser/{file_name}.json"
    with open (file_path,'w',encoding = 'utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent= 4)