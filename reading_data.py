import pandas as pd
import plotly.express as px

# Load all countries data to calculate true OECD average
# Run export_all_data.R first to generate all_countries_reading.csv
df_all = pd.read_csv('all_countries_reading.csv')

# Calculate actual OECD average from all countries
oecd_avg = (
    df_all
    .groupby('year', as_index=False)['read']
    .mean()
)
oecd_avg.columns = ['year', 'mean_read']
oecd_avg['country_name'] = 'OECD Average'

# Load Nordic countries data
df_nordic = pd.read_csv('nordic_reading.csv')

# Compute the average reading score for each year and country
yearly = (
    df_nordic
    .groupby(['year', 'country'], as_index=False)['read']
    .mean()
)
yearly.columns = ['year', 'country', 'mean_read']

# Map country codes to full names
country_names = {
    'FIN': 'Finland',
    'SWE': 'Sweden',
    'NOR': 'Norway',
    'DNK': 'Denmark',
    'ISL': 'Iceland'
}
yearly['country_name'] = yearly['country'].map(country_names)

# Combine Nordic data with calculated OECD average
combined = pd.concat([yearly[['year', 'mean_read', 'country_name']], oecd_avg])

# Plot the trend for all countries
fig = px.line(
    combined,
    x='year',
    y='mean_read',
    color='country_name',
    markers=True,
    title='Nordic Countries PISA Reading Scores by Year',
    labels={'year': 'Year', 'mean_read': 'Mean Reading Score', 'country_name': 'Country'},
    color_discrete_map={'OECD Average': 'gray'}
)

# Make OECD average line dashed
for trace in fig.data:
    if trace.name == 'OECD Average':
        trace.line.dash = 'dash'

fig.show()