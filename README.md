# **ReviewRadar**

- **[Documentation](https://paraskevasleivadaros.gitlab.io/docusaurus/)**

## How to run the project

Install Python dependencies in the activated Python environment:

```sh
pip install -r requirements.txt
```

Proxy awareness:

```sh
pip install --proxy=http://icache.intracomtel.com:80 -r requirements.txt
```

Specifically for sqlalchemy, do an upgrade if necessary:
```sh
pip install --upgrade --force-reinstall flask-sqlalchemy sqlalchemy
```

Create a [new API key](https://platform.openai.com/account/api-keys) and set it to the `OPENAI_API_KEY` environment variable beforehand.

On Windows:

```bash
set OPENAI_API_KEY="sk-..."
```

Install Tesseract to perform text recognition (OCR = optical character recognition). The latest installer can be downloaded [here](https://github.com/UB-Mannheim/tesseract/wiki). Tesseract should be  installed in the directory which is suggested during the installation. The path for Tesseract will be:
```
C:\Program Files\Tesseract-OCR\tesseract.exe
```
- Add a new PATH in the environment variables that points to C:\Program Files\Tesseract-OCR
- Set a new varable named TESSDATA_PREFIX that points to C:\Program Files\Tesseract-OCR\tessdata
- (You may need to open VSCode in Administrator mode)

Before running the app, run the following command to download individual data packages neccesary for NLTK (if behind a proxy, enable the line in the `punkt.py` file):

```python
python punkt.py
```

Run the Streamlit project:

```python
streamlit run app.py
```

## Resources

- **[YouTube Tutorial](https://www.youtube.com/watch?v=szczpgOEdXs) Sentiment Analysis with BERT Neural Network**
- **[GitHub Repository](https://github.com/nicknochnack/BERTSentiment) Sentiment Analysis with BERT Neural Network**
- **[Streamlit](https://streamlit.io/) to build a data science web app**
- **[Pandasai](https://pandas-ai.com/) to generate Pandas code from a query through** 
- **[OpenAI GPT-3.5](https://platform.openai.com/docs/api-reference)**
- **[streamlit-pandasai](https://github.com/worldline/streamlit-pandasai)**
- **[streamlit-tags](https://socialify.git.ci/gagan3012/streamlit-tags/image?descriptionEditable=Tags%20in%20Streamlit&language=1&logo=https%3A%2F%2Fpbs.twimg.com%2Fprofile_images%2F1366779897423810562%2Fkn7ucNPv.png&owner=1&stargazers=1&theme=Light)**
- **[Bootstrap Icons](https://icons.getbootstrap.com/)**
- **[Streamlit Emojis](https://emojidb.org/streamlit-emojis)**
- **[streamlit-option-menu](https://github.com/victoryhb/streamlit-option-menu)**
- **[Streamlit Star Rating Component](https://github.com/flucas96/streamlit_star_rating)**
- **[Extract Text From Images](https://www.youtube.com/watch?v=PY_N1XdFp4w) OCR with tesseract to detect menu texts**
- **[realtime-text-detection](https://github.com/soham2710/realtime-text-detection/)**
- **[Tesseract](https://tesseract-ocr.github.io/tessdoc/Installation.html)**
- **[Tesseract windows installer](https://github.com/UB-Mannheim/tesseract/wiki)**

## Future Enhancements: 
- [Building a RAG-Based Digital Restaurant Menu with LlamaIndex and W&B Weave](https://wandb.ai/byyoung3/ml-news/reports/Building-a-RAG-Based-Digital-Restaurant-Menu-with-LlamaIndex-and-W-B-Weave--Vmlldzo2NjE5Njkw)

## Files Descriptions

- **Recipes.ipynb**
Cleans dataset RecipeReviews.csv and add a column in the end with the BERT sentiment analysis (grading 1 to 5). Then saves the new dataset as RecipeReviewsNew.csv

- **app.py**
Starting point: the main dashboard in Streamlit

- **st_opencv.py**
OpenCV video in Streamlit connected to smartphone camera

- **views/st_search.py**
Search with keywords component - based on streamlit-tags

- **views/st_gpt.py**
Ask OpenAI API for insights on Dataset

- **views/st_createImage.py**
GenAI image generation, let AI imagine how a dish looks like

- **views/st_menu.py**
Create your own personalised menu

- **views/st_wordcloud.py**
Generates a wordcloud on the fly based on reviews' most popular words, also displays top words related to food based on Natural Language Toolkit (NLTK) library 

- **views/st_feedback.py**
Shows rating of 1 to 5 stars for reinforcement learning

- **views/st_insights.py**
Proposing points of improvement for recipes, showing top recipes, etc

- **views/st_ocr.py**
OCR reads from mobile camera, matches results with pickle dataset and grades them based on star rating in dataset

- **punkt.py**
Must run before running main app, to download individual data packages neccesary for NLTK (if behind a proxy, enable the line in the punkt.py file)

- **keywords.py**
Displays top keywords extracted from the 'text' column of the dataset related to food based on Natural Language Toolkit (NLTK) library 

- **ocr.py**
OCR reads image images/menu.png, matches results with pickle dataset and grades them based on star rating in dataset

- **convert_to_pickle.py**
Given a .csv file inside /data folder, it converts it to /data/recipes.pkl

## Tech Stack
<p align="left">
  <!-- Python -->
  <a href="https://python.org" target="_blank">
    <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/python/python-original.svg" alt="python" width="40" height="40"/>
  </a>
  <!-- Jupyter -->
  <a href="https://jupyter.org" target="_blank">
    <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/jupyter/jupyter-original-wordmark.svg" alt="jupyter" width="40" height="40"/>
  </a>
  <!-- Flask, representing Flask-SQLAlchemy -->
  <a href="https://flask.palletsprojects.com/" target="_blank">
    <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/flask/flask-original-wordmark.svg" alt="flask" width="40" height="40"/>
  </a>
  <!-- SQLAlchemy -->
  <a href="https://www.sqlalchemy.org/" target="_blank">
    <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/sqlalchemy/sqlalchemy-original.svg" alt="sqlalchemy" width="40" height="40"/>
  </a>
  <!-- Pandas -->
  <a href="https://pandas.pydata.org/" target="_blank">
    <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/pandas/pandas-original-wordmark.svg" alt="pandas" width="40" height="40"/>
  </a>
  <!-- Numpy -->
  <a href="https://numpy.org/" target="_blank">
    <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/numpy/numpy-original.svg" alt="numpy" width="40" height="40"/>
  </a>
  <!-- OpenCV -->
  <a href="https://opencv.org/" target="_blank">
    <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/opencv/opencv-original.svg" alt="opencv" width="40" height="40"/>
  </a>
</p>
