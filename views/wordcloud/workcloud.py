from pathlib import Path
import matplotlib.pyplot as plt
from wordcloud import STOPWORDS, WordCloud
import numpy as np
from PIL import Image

def createWordCloud(text):
    stopwords = STOPWORDS
    custom_mask = np.array(Image.open("../analyzing-customer-reviews-for-an-elevated-food-and-hospitality-experience/views/cloud.png"))
    wc = WordCloud(background_color="white", stopwords=stopwords, height=600, width=400, mask=custom_mask)
    wc.generate(text)
    # store to file
    wc.to_file("wordcloud_output.png")