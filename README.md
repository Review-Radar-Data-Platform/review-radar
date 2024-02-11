# **RECIPE Analysis**

**Participation in AI Hackathon Greece**

- **ACEin AUEB, Troias 2, Athens, Ground floor**
- **16-18 February, 2024**
- **[Hackathon Website](https://www.hackathongreece.ai/)**    

## **Resources**

- **[YouTube Tutorial](https://www.youtube.com/watch?v=szczpgOEdXs) Sentiment Analysis with BERT Neural Network**
- **[GitHub Repository](https://github.com/nicknochnack/BERTSentiment) Sentiment Analysis with BERT Neural Network**
- **[Streamlit](https://streamlit.io/) to build a data science web app**
- **[Pandasai](https://pandas-ai.com/) to generate Pandas code from a query through** 
- **[OpenAI GPT-3.5](https://platform.openai.com/docs/api-reference)**
- **[streamlit-pandasai](https://github.com/worldline/streamlit-pandasai)**
- **[streamlit-tags](https://socialify.git.ci/gagan3012/streamlit-tags/image?descriptionEditable=Tags%20in%20Streamlit&language=1&logo=https%3A%2F%2Fpbs.twimg.com%2Fprofile_images%2F1366779897423810562%2Fkn7ucNPv.png&owner=1&stargazers=1&theme=Light)**
- **[Bootstrap Icons](https://icons.getbootstrap.com/)**
- **[streamlit-option-menu](https://github.com/victoryhb/streamlit-option-menu)**
- **[Streamlit Star Rating Component](https://github.com/flucas96/streamlit_star_rating)**
- **[Extract Text From Images](https://www.youtube.com/watch?v=PY_N1XdFp4w)**

## Project Tasks 

- [x] Gitlab Repo (add team member) -> @paraskevasleivadaros
- [x] Search by keyword -> @MTsotros 
- [x] OpenCV video in Streamlit connected to smartphone camera
- [x] Streamlit UI Dashboard -> @MTsotros 
- [x] Wordcloud for Recipe Task -> @dimyjimy 
- [ ] Metrics for StreamlitUI -> @dimyjimy 
- [x] Reinforcement Learning UI -> @MTsotros 
- [ ] Reinforcement Learning στα Recipes -> @dimyjimy 
- [ ] OCR Menu -> @MTsotros and @alex.veremis 
- [ ] Demo -> @all 

## Project Tasks (In Progress)
- [ ] ChatGPT API Call -> Tabs / Tables / Sheets -> @dimyjimy and @paraskevasleivadaros 

## Run the project

Install Python dependencies in the activate Python environment:

```sh
pip install -r requirements.txt
```

Create a [new API key](https://platform.openai.com/account/api-keys) and set it to the `OPENAI_API_KEY` environment variable beforehand.

On Windows:

```bash
set OPENAI_API_KEY="sk-..."
```

Run the Streamlit project:

```sh
streamlit run st_menu.py
```

## Files Descriptions

- **st_menu.py**
The main dashboard in Streamlit

- **data.py**
Called from streamlit_app.py. Functions to load .pkl or .csv datasets

- **st_opencv.py**
OpenCV video in Streamlit connected to smartphone camera

- **views/st_search.py**
Search with keywords component - based on streamlit-tags

- **views/st_gpt.py**
Ask OpenAI API for insights on Dataset

- **views/st_wordcloud.py**
Shows an pregenerated image of a wordcloud

- **views/st_feedback.py**
Shows rating of 1 to 5 stars for reinforcement learning

- **convert_to_pickle.py**
Given a .csv file inside /data folder, it converts it to /data/recipes.pkl

- **Recipes.ipynb**
Cleans dataset RecipeReviews.csv and add a column in the end with the BERT sentiment analysis (grading 1 to 5). Then saves the new dataset as RecipeReviewsNew.csv

