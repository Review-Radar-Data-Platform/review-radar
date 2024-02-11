import streamlit as st
from streamlit_tags import st_tags

def main():

    ListB = ["This is a phrase with One and Four.",
            "Another phrase with two.",
            "A third phrase with tag1, tag2, and tag3.",
            "This phrase does not contain any of the tags."]

    def contains_tags(phrase, tags):
        # Check if all tags are present in the phrase (case insensitive)
        return all(tag.lower() in phrase.lower() for tag in tags)

    def filter_phrases_by_tags(ListA, ListB):
        # Initialize an empty list to store phrases containing tags from ListA
        filtered_phrases = []
        
        # Iterate through each phrase in ListB
        for phrase in ListB:
            # Check if the phrase contains all tags from ListA
            if contains_tags(phrase, ListA):
                filtered_phrases.append(phrase)
        
        return filtered_phrases

    maxtags = 10 #st.slider('Number of tags allowed?', 1, 10, 3, key='jfnkerrnfvikwqejn')

    keywords = st_tags(
        label='# Search Dataset:',
        text='Press enter to add more',
        value=['Zero', 'One', 'Two'],
        suggestions=['five', 'six', 'seven', 'eight', 'nine', 'three', 'eleven', 'ten', 'four'],
        maxtags=maxtags,
        key="aljnf")

    st.write("### Lists:")

    st.write(ListB)
    st.write(keywords)

    filtered_phrases = filter_phrases_by_tags(keywords, ListB)

    st.write("### Phrases containing all tags from keywords:")

    for phrase in filtered_phrases:
        st.write(phrase)

if __name__ == "__main__":
    main()        