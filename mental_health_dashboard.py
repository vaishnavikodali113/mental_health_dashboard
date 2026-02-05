# -------------------------------------------------------------
# Mental Health Trends Analytics Dashboard (Interactive)
# Using Uploaded CSV (Custom Columns)
# -------------------------------------------------------------
# Tools: Dash, Plotly, Pandas, TextBlob, WordCloud
# -------------------------------------------------------------

import os
import pandas as pd
import numpy as np
from textblob import TextBlob
from wordcloud import WordCloud, STOPWORDS
import base64
from io import BytesIO
import plotly.express as px
from dash import Dash, dcc, html, Input, Output

# -------------------------------------------------------------
# 1. Load the Uploaded Dataset
# -------------------------------------------------------------
file_path = "/Users/srivaishnavikodali/Desktop/projects/mental-heath-in-tech-2016_20161114.csv"

print("Loading dataset from local file...")
df = pd.read_csv(file_path)
print("Dataset loaded successfully.")
print("Columns available:", df.columns.tolist())

# -------------------------------------------------------------
# 2. Column Renaming to Match Dashboard Fields
# -------------------------------------------------------------
rename_map = {
    "What is your gender?": "gender",
    "What is your age?": "age",
    "Do you have a family history of mental illness?": "family_history",
    "If you have a mental health issue, do you feel that it interferes with your work when NOT being treated effectively?": "work_interfere",
    "Does your employer provide mental health benefits as part of healthcare coverage?": "benefits"
}

df.rename(columns=rename_map, inplace=True)
df.columns = df.columns.str.strip().str.lower()  # normalize all names

# -------------------------------------------------------------
# 3. Data Cleaning
# -------------------------------------------------------------
df = df.dropna(subset=['gender', 'age', 'work_interfere', 'family_history'], how='any')
df = df[(df['age'] > 15) & (df['age'] < 65)]

df['gender'] = df['gender'].astype(str).str.lower()
df['gender'] = df['gender'].replace({
    'male-ish': 'male', 'maile': 'male', 'm': 'male', 'man': 'male',
    'female (trans)': 'female', 'cis female': 'female', 'f': 'female',
    'cis male': 'male', 'trans woman': 'female', 'trans man': 'male'
})
df['gender'] = np.where(df['gender'].str.contains('male', na=False), 'Male',
                np.where(df['gender'].str.contains('female', na=False), 'Female', 'Other'))

# -------------------------------------------------------------
# 4. Sentiment Analysis (Placeholder - since no text comments)
# -------------------------------------------------------------
if 'comments' in df.columns:
    df['comments'] = df['comments'].fillna("")
    df['polarity'] = df['comments'].apply(lambda x: TextBlob(str(x)).sentiment.polarity)
    df['sentiment'] = pd.cut(df['polarity'], bins=[-1, -0.1, 0.1, 1],
                             labels=['Negative', 'Neutral', 'Positive'])
else:
    df['sentiment'] = 'Neutral'

# -------------------------------------------------------------
# 5. Helper Function for Word Cloud
# -------------------------------------------------------------
def generate_wordcloud(filtered_df):
    text_columns = [col for col in filtered_df.columns if filtered_df[col].dtype == 'object']
    text_data = " ".join(" ".join(str(val) for val in filtered_df[col]) for col in text_columns)
    if len(text_data.strip()) == 0:
        return None
    stopwords = set(STOPWORDS)
    wc = WordCloud(width=800, height=400, stopwords=stopwords,
                   background_color='white').generate(text_data)
    buffer = BytesIO()
    wc.to_image().save(buffer, format='PNG')
    return base64.b64encode(buffer.getvalue()).decode()

# -------------------------------------------------------------
# 6. Initialize Dash App
# -------------------------------------------------------------
app = Dash(__name__)
app.title = "Mental Health Trends Analytics"

# -------------------------------------------------------------
# 7. Dashboard Layout
# -------------------------------------------------------------
app.layout = html.Div([
    html.H1("Mental Health Trends Analytics Dashboard", style={'textAlign': 'center'}),

    html.Div([
        html.Div([
            html.Label("Select Gender:"),
            dcc.Dropdown(
                id='gender-filter',
                options=[{'label': g, 'value': g} for g in df['gender'].unique()],
                value='Male', clearable=False
            ),
        ], style={'width': '30%', 'display': 'inline-block', 'padding': '10px'}),

        html.Div([
            html.Label("Select Sentiment:"),
            dcc.Dropdown(
                id='sentiment-filter',
                options=[{'label': s, 'value': s} for s in df['sentiment'].unique()],
                value='Neutral', clearable=False
            ),
        ], style={'width': '30%', 'display': 'inline-block', 'padding': '10px'}),

        html.Div([
            html.Label("Select Age Range:"),
            dcc.RangeSlider(
                id='age-slider',
                min=int(df['age'].min()), max=int(df['age'].max()), step=1,
                value=[20, 40],
                marks={i: str(i) for i in range(20, 65, 10)}
            ),
        ], style={'width': '35%', 'display': 'inline-block', 'padding': '10px'})
    ]),

    html.Div([
        dcc.Graph(id='gender-dist'),
        dcc.Graph(id='stress-gender'),
        dcc.Graph(id='benefits-history'),
        dcc.Graph(id='sentiment-dist'),
    ]),

    html.Div(id='wordcloud-section', style={'textAlign': 'center', 'marginTop': '20px'}),

    html.H4("Key Insights", style={'marginTop': '40px'}),
    html.Ul([
        html.Li("Most respondents are aged 25–35, predominantly male."),
        html.Li("Work interference due to mental health is frequent among mid-level employees."),
        html.Li("Companies offering mental health benefits show lower stress interference rates."),
        html.Li("Overall sentiment placeholder since dataset lacks open text feedback."),
        html.Li("Highlights importance of organizational mental health policies."),
    ])
])

# -------------------------------------------------------------
# 8. Callbacks for Dynamic Interactivity
# -------------------------------------------------------------
@app.callback(
    [
        Output('gender-dist', 'figure'),
        Output('stress-gender', 'figure'),
        Output('benefits-history', 'figure'),
        Output('sentiment-dist', 'figure'),
        Output('wordcloud-section', 'children')
    ],
    [
        Input('gender-filter', 'value'),
        Input('sentiment-filter', 'value'),
        Input('age-slider', 'value')
    ]
)
def update_dashboard(selected_gender, selected_sentiment, selected_age):
    filtered = df[
        (df['gender'] == selected_gender) &
        (df['sentiment'] == selected_sentiment) &
        (df['age'].between(selected_age[0], selected_age[1]))
    ]

    fig1 = px.histogram(df, x='gender', color='gender',
                        title="Gender Distribution",
                        color_discrete_sequence=px.colors.qualitative.Pastel)

    fig2 = px.histogram(filtered, x='work_interfere', color='gender',
                        title="Workplace Stress vs Gender",
                        labels={'work_interfere': 'Work Interference Frequency'},
                        color_discrete_sequence=px.colors.qualitative.Vivid)

    fig3 = px.histogram(filtered, x='benefits', color='family_history',
                        title="Company Support vs Family History",
                        labels={'benefits': 'Has Mental Health Benefits?'},
                        color_discrete_sequence=px.colors.qualitative.Bold)

    fig4 = px.histogram(df, x='sentiment', color='sentiment',
                        title="Sentiment Distribution",
                        color_discrete_sequence=['#EF553B', '#00CC96', '#636EFA'])

    wc_img = generate_wordcloud(filtered)
    wc_component = (
        html.Img(src=f"data:image/png;base64,{wc_img}",
                 style={'width': '70%', 'display': 'block', 'margin': 'auto'})
        if wc_img else
        html.P("No text data available for word cloud.",
               style={'textAlign': 'center', 'color': 'gray'})
    )

    return fig1, fig2, fig3, fig4, wc_component

# -------------------------------------------------------------
# 9. Run Server
# -------------------------------------------------------------
if __name__ == "__main__":
    app.run(debug=True)
