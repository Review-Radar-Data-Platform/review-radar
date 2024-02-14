import streamlit as st 
from streamlit_option_menu import option_menu
from views import st_gpt, st_search, st_wordcloud, st_feedback, st_ocr, st_insights, st_kahoot

st.set_page_config(layout="wide")

logo_url = './images/aihackathon.jpg'
st.sidebar.image(logo_url, width=290)

with st.sidebar:

    #st.header("MULTPAGE WITH OPTION MENU")

    selected = option_menu(
        menu_title="RECIPES Analysis", 
        options=["Search", "Word Cloud",  "Ask PandasAI", 'Insights', 'Give Feedback', 'OCR Demo', 'Kahoot!'],                 
        icons=['binoculars', 'filter-square', "list-task", 'bar-chart-line', 'box2-heart', 'phone-flip', 'gem'], 
        menu_icon="cast", 
        default_index=0,
        styles={
            "container": {"padding": "0!important", "background-color": "#fafafa"},
            "icon": {"color": "orange", "font-size": "25px"}, 
            "menu-title": {"font-size": "25px", "font-family": "Helvetica" },
        }
    )

if selected=="Search":
    st_search.main()

if selected=="Ask PandasAI":
    st_gpt.main()

if selected=="Give Feedback":
    st_feedback.main()

if selected=="Insights":
    st_insights.main()

if selected=="Word Cloud":
    st_wordcloud.main()

if selected=="OCR Demo":
    st_ocr.main()   

if selected=="Kahoot!":
    st_kahoot.main()  