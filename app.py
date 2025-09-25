import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud

# Load dataset
df = pd.read_csv('metadata.csv')
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
df['year'] = df['publish_time'].dt.year
df['journal'] = df['journal'].fillna('Unknown')

st.title("CORD-19 Data Explorer")
st.write("Interactive exploration of COVID-19 research metadata")

# Sidebar filters
st.sidebar.header("Filters")
year_range = st.sidebar.slider(
    "Select Year Range", 
    int(df['year'].min()), 
    int(df['year'].max()), 
    (2020, 2021)
)

# Filter dataset
filtered_df = df[(df['year'] >= year_range[0]) & (df['year'] <= year_range[1])]

# Show dataset preview
st.subheader("Sample of Filtered Data")
st.dataframe(filtered_df[['title', 'journal', 'year']].head(20))

# Publications by year
st.subheader("Publications by Year")
year_counts = filtered_df['year'].value_counts().sort_index()
st.bar_chart(year_counts)

# Top Journals
st.subheader("Top Journals")
top_journals = filtered_df['journal'].value_counts().head(10)
fig, ax = plt.subplots(figsize=(8,5))
sns.barplot(x=top_journals.values, y=top_journals.index, ax=ax, palette="Blues_r")
ax.set_title("Top 10 Journals")
st.pyplot(fig)

# Word Cloud
st.subheader("Word Cloud of Paper Titles")
titles = " ".join(filtered_df['title'].dropna())
if titles:
    wordcloud = WordCloud(width=800, height=400, background_color="white").generate(titles)
    fig, ax = plt.subplots(figsize=(10,5))
    ax.imshow(wordcloud, interpolation="bilinear")
    ax.axis("off")
    st.pyplot(fig)
else:
    st.write("No titles available for this selection.")
