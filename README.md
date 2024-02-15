# **RECIPE Analysis**

**Participation in AI Hackathon Greece**

- **ACEin AUEB, Troias 2, Athens, Ground floor**
- **16-18 February, 2024**
- **[Hackathon Website](https://www.hackathongreece.ai/)**    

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

## Project Tasks 
- [x] Gitlab Repo and Trello Dashboards -> @paraskevasleivadaros
- [x] Search by keyword -> @MTsotros 
- [x] OpenCV video in Streamlit connected to smartphone camera
- [x] Streamlit UI Dashboard -> @MTsotros 
- [x] Wordcloud for Recipe Task -> @dimyjimy 
- [ ] Insights for StreamlitUI -> @dimyjimy, @MTsotros, @paraskevasleivadaros
- [x] Reinforcement Learning UI -> @MTsotros 
- [x] PandasAI Tabs, Table -> @MTsotros, @dimyjimy, @paraskevasleivadaros 
- [ ] ~~Reinforcement Learning στα Recipes -> @dimyjimy~~
- [x] OCR Menu -> @MTsotros
- [ ] Kahoot Game -> @MTsotros 
- [x] Beautify dataframe question frame by adding sample questions like chatgpt -> @MTsotros
- [ ] GenAI: Create Image of Recipe -> @alex.veremis
- [ ] Create menu based on the best trends, categories (eg. soups, salads etc.) or different cuisines (Italian, French, Mexican) ->  @MTsotros, @dimyjimy, @paraskevasleivadaros 

## Brainstorming
- Fake reviews or mis-clicks
- Recipe popularity over time
- Docosaurus last presentation slide
- https://chat.openai.com/g/g-no619flfr-flavor-analyst
- Demo: Future Application Proposals based on project eg. efood implementation 
- Present also an AI generated image based on the recipe ingredients or it's name
- Reverse search ingredients on the dataset based on a supplied photo of food (image recognition)
- Audio cues of recipes using a text-to-speech API for people with vision problems (accessibility)
- GenAI to create menus based on food categories eg. soups, salads etc. or based on different cuisines like Greek, Italian, Mexican, French.

## Presentation Structure
- [ ] **Introduction Slide**: Create an engaging opening slide that introduces the team, outlines the presentation's purpose, and hooks the audience's interest.
- [ ] **Problem Statement Slide**: Clearly define the problem your project addresses, using data or anecdotes to illustrate the urgency and relevance of the issue.
- [ ] **Solution Overview Slide**: Present a concise overview of your solution, highlighting its innovative aspects and how it addresses the problem.
- [ ] **Technology and Methodology Slide**: Detail the technologies used and the methodology applied in developing your solution, emphasizing any unique approaches or tools.
- [ ] **QR Code for Demo**: Include a QR code linking to a live demo or video walkthrough of your solution, allowing the audience to explore it in more detail.
- [ ] **Impact and Benefits Slide**: Show the potential impact of your solution on the food and hospitality industry, including both immediate and long-term benefits.

### Design and Visuals
- [ ] **Graphs and Data Visualization**: Design clear and compelling graphs and visualizations to represent key data points and findings, ensuring they are easy to understand and support your narrative.

### Rehearsal and Delivery
- [ ] **Presentation Script**: Write a detailed script for the presentation, ensuring a coherent flow and that all key points are covered within the allotted time.
- [ ] **Timing Practice**: Rehearse the presentation multiple times to perfect the timing, ensuring it fits within the hackathon's guidelines without rushing or dragging.
- [ ] **Q&A Preparation**: Anticipate potential questions from the judges and prepare concise, informative answers to strengthen your presentation and showcase your project's depth.

### Feedback and Iteration
- [ ] **Feedback Collection**: After each rehearsal, gather feedback from team members on both the content and delivery of your presentation.
- [ ] **Final Rehearsal**: Conduct a final rehearsal incorporating all feedback, focusing on delivering a polished and confident presentation.

## Files Descriptions

- **app.py**
Starting point: the main dashboard in Streamlit

- **data.py**
Called from streamlit_app.py. Functions to load .pkl or .csv datasets

- **st_opencv.py**
OpenCV video in Streamlit connected to smartphone camera

- **views/st_search.py**
Search with keywords component - based on streamlit-tags

- **views/st_gpt.py**
Ask OpenAI API for insights on Dataset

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

- **Recipes.ipynb**
Cleans dataset RecipeReviews.csv and add a column in the end with the BERT sentiment analysis (grading 1 to 5). Then saves the new dataset as RecipeReviewsNew.csv

## Tech Stack
<p align="left"> 
  <a href="https://python.org" target="_blank"> 
    <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/python/python-original.svg" alt="python" width="40" height="40"/> 
  </a>
  <a href="https://jupyter.org" target="_blank"> 
    <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/jupyter/jupyter-original-wordmark.svg" alt="jupyter" width="40" height="40"/> 
  </a>
</p>
