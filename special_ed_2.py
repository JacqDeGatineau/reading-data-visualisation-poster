import pandas as pd
import plotly.graph_objects as go

# Load the data with proper encoding for Finnish characters
df = pd.read_csv('erityistuki_muutos_2011_2024.csv', 
                 sep=';',
                 skiprows=2,
                 encoding='latin-1')

# Extract the data
# Row 0: Tehostettua tukea (intensive support)
# Row 1: Kaikki oppilaat (all students)
intensive_2011 = int(df.iloc[0, 2])
intensive_2024 = int(df.iloc[0, 3])
total_2011 = int(df.iloc[1, 2])
total_2024 = int(df.iloc[1, 3])

# Calculate the increase
increase = intensive_2024 - intensive_2011
percent_increase = ((intensive_2024 - intensive_2011) / intensive_2011) * 100

# Calculate proportions of the 2024 total
percent_baseline_2011 = (intensive_2011 / intensive_2024) * 100
percent_growth = (increase / intensive_2024) * 100

# Create delta pie chart showing composition of 2024 numbers
fig = go.Figure()

fig.add_trace(go.Pie(
    labels=['2011 Baseline', f'Growth Since 2011<br>(+{percent_increase:.0f}%)'],
    values=[intensive_2011, increase],
    marker=dict(colors=['#2F4477', '#E66A00']),
    textinfo='label+value+percent',
    textposition='auto',
    textfont=dict(size=13, family='Lexend, sans-serif'),
    hole=0.4,
    rotation=90,
    direction='clockwise',
    sort=False
))

fig.update_layout(
    title=dict(
        text=f'Growth in Intensive Support Students: 2011-2024<br><sub>Total 2024: {intensive_2024:,} students</sub>',
        font=dict(size=18, family='Lexend, sans-serif'),
        x=0.5,
        xanchor='center'
    ),
    showlegend=False,
    annotations=[
        dict(
            text=f'+{increase:,}<br>students<br>since 2011',
            x=0.5, y=0.5,
            font=dict(size=16, family='Lexend, sans-serif', color='#E74C3C', weight='bold'),
            showarrow=False,
            xref='paper',
            yref='paper'
        )
    ],
    width=700,
    height=600,
    paper_bgcolor='rgba(0,0,0,0)',
    plot_bgcolor='rgba(0,0,0,0)'
)

#fig.show()

# Uncomment below to export as PNG with transparent background
fig.write_image("special_ed_growth.png")