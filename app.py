import streamlit as st 
from streamlit_option_menu import option_menu

import st_trends
from views import st_gpt, st_search, st_wordcloud, st_feedback, st_ocr, st_insights, st_createImage, st_kahoot, st_menu

st.set_page_config(
    page_title="ReviewRadar",
    page_icon="📡",
    layout="wide"
)

logo_url = './images/logo.png'
st.sidebar.image(logo_url, width=290)

with st.sidebar:

    #st.header("MULTPAGE WITH OPTION MENU")

    selected = option_menu(
        menu_title="", 
        options=["Search", "Word Cloud",  "Chat with me", 'Insights', 'Image Generation', 'Give Feedback',
                 'Personalized Menu', 'OCR Demo', 'Kahoot!', 'Menu generation'],
        icons=['binoculars', 'filter-square', "list-task", 'bar-chart-line', 'image', 'box2-heart', 'menu-up', 'phone-flip', 'gem'],
        # menu_icon="cast",
        default_index=0,
        styles={
            "container": {"padding": "0!important", "background-color": "#fafafa"},
            "icon": {"color": "orange", "font-size": "25px"}, 
            "menu-title": {"font-size": "25px", "font-family": "Helvetica" },
        }
    )

if selected=="Search":
    st_search.main()

if selected=="Chat with me":
    st_gpt.main()

if selected=="Give Feedback":
    st_feedback.main()

if selected=="Insights":
    st_insights.main()

if selected=="Image Generation":
    st_createImage.main()

if selected=="Word Cloud":
    st_wordcloud.main()

if selected=="OCR Demo":
    st_ocr.main()   

if selected=="Kahoot!":
    st_kahoot.main()

if selected=="Menu generation":
    st_menu.main()

