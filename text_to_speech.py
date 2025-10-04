'''The idea behind this project is to extract an article from 
a website and convert it into a playable audio file in mp3 format.'''

import requests
from bs4 import BeautifulSoup
from gtts import gTTS

# Function that extracts the text of an article from a URL
def extract_text_from_url(url):
    
    # Fetch the HTML content
    try:
        page = requests.get(url)
        page.raise_for_status() # Check for HTTP errors
        soup = BeautifulSoup(page.text, 'html.parser')
    except:
        print('Error opening the webpage') # Exception for other errors

    # Find the article
    content = soup.find('article')

    # Find every paragraph and add it to a list
    article = []
    for i in content.find_all('p'):
        article.append(i.text)

    # Join paragraphs
    text = '\n'.join(article)
    
    return text

# Function to convert a text file to a mp3 file
def convert_text_to_mp3(text, mp3_file):
    
    text_to_voice = gTTS(text=text)
    text_to_voice.save(mp3_file)
    return mp3_file

# Use of function extract_text_from_url
text = extract_text_from_url('https://foodtank.com/news/2025/09/all-hands-on-deck-for-our-planet-scaling-regenerative-agriculture-with-collaboration/')

# Use of function convert_text_to_mp3
voice_text = convert_text_to_mp3(text, 'article.mp3')
