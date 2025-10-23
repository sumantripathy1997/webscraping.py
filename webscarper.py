import requests
from bs4 import BeautifulSoup
import time
#requesting the website
URL= "https://www.bbc.com/"
response=requests.get(URL)
print("The resonse code is :",response)

#parser the html document
soup=BeautifulSoup(response.content,'html.parser')


#extract the news headline  from html
headlines= soup.find_all('h2')

#display the headlines
for headline in headlines:
    print(headline.text, end= "\r")
    time.sleep(1)