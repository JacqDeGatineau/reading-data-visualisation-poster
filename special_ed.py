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

# Calculate percentages
percent_intensive_2011 = (intensive_2011 / total_2011) * 100
percent_intensive_2024 = (intensive_2024 / total_2024) * 100

# Create nested pie chart data
# Inner ring: 2011 data
# Outer ring: 2024 data
fig = go.Figure()

# Add 2011 data (inner pie)
fig.add_trace(go.Pie(
    #labels=['Students with<br>Intensive Support<br>2011', 'Other Students<br>2011'],
    values=[percent_intensive_2011, 100 - percent_intensive_2011],
    marker=dict(colors=['#2E4A80', '#E8EDF4']),
    textinfo='percent',
    textfont=dict(size=12, family='Lexend, sans-serif'),
    hole=0.5,
    domain={'x': [0.15, 0.85], 'y': [0.15, 0.85]},
    rotation=0,  # Start at 12 o'clock position
    direction='clockwise',
    sort=False,
    name='2011'
))

# Add 2024 data (outer pie)
fig.add_trace(go.Pie(
   #labels=['Students with<br>Intensive Support<br>2024', 'Other Students<br>2024'],
    values=[percent_intensive_2024, 100 - percent_intensive_2024],
    marker=dict(colors=['#2E4A80', '#E8EDF4']),
    textinfo='percent',
    textfont=dict(size=12, family='Lexend, sans-serif'),
    hole=0.7,
    domain={'x': [0, 1], 'y': [0, 1]},
    rotation=0,  # Start at 12 o'clock position
    direction='clockwise',
    sort=False,
    name='2024'
))

fig.update_layout(
    showlegend=False,
    annotations=[
        dict(
            text=f'2011: {percent_intensive_2011:.1f}%<br>({intensive_2011:,} / {total_2011:,})<br><br>2024: {percent_intensive_2024:.1f}%<br>({intensive_2024:,} / {total_2024:,})',
            x=0.5, y=0.5,
            font=dict(size=14, family='Lexend, sans-serif'),
            showarrow=False,
            xref='paper',
            yref='paper'
        )
    ]
)

fig.show()