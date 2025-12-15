import pandas as pd
import plotly.graph_objects as go

# Load all countries data to calculate true OECD average
df_all = pd.read_csv('all_countries_reading.csv')

# Calculate actual OECD average from all countries
oecd_avg = (
    df_all
    .groupby('year', as_index=False)['read']
    .mean()
)
oecd_avg.columns = ['year', 'mean_read']

# Load Finland data
df_finland = pd.read_csv('finland_reading.csv')

# Compute the average reading score for each year (Finland)
finland_yearly = (
    df_finland
    .groupby('year', as_index=False)['read']
    .mean()
)
finland_yearly.columns = ['year', 'mean_read']

# Create figure
fig = go.Figure()

# Add Finland as filled area chart (fill to bottom of chart)
fig.add_trace(go.Scatter(
    x=finland_yearly['year'],
    y=finland_yearly['mean_read'],
    fill='tonexty',
    fillcolor='#2E4A80',
    line=dict(color='#2E4A80', width=2),
    name='Finland',
    mode='lines'
))

# Add a baseline at y=450 (invisible) to fill from
fig.add_trace(go.Scatter(
    x=finland_yearly['year'],
    y=[478] * len(finland_yearly),
    fill=None,
    line=dict(color='rgba(0,0,0,0)', width=0),
    showlegend=False,
    hoverinfo='skip'
))

# Reorder traces so baseline comes first
fig.data = fig.data[::-1]

# Add OECD average as dotted line on top
"""fig.add_trace(go.Scatter(
    x=oecd_avg['year'],
    y=oecd_avg['mean_read'],
    line=dict(color='white', dash='dot', width=2),
    name='OECD Average',
    mode='lines'
))"""

# Update layout
fig.update_layout(
    title='Finnish PISA Reading Scores by Year',
    font=dict(family='Lexend, sans-serif'),
    xaxis=dict(
        range=[2000, 2022],
        tickfont=dict(size=12),
        ticklabelstandoff=20
    ),
    yaxis=dict(
        range=[478, 549],
        tickfont=dict(size=12),
        ticklabelstandoff=20
    ),
    hovermode='x unified',
    showlegend=False,
)

fig.show()