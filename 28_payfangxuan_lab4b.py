import plotly.express as px
import pandas as pd
import dash
from dash import dcc
from dash import html
from dash.dependencies import Input, Output

app = dash.Dash(__name__)
df = pd.read_csv('gapminderDataFiveYear.csv')

year_options = []
for year in df['year'].unique():
    year_options.append({'label': str(year), 'value': year})

app.layout = html.Div([
    html.H2('Interactivity through Radio Items'),
    dcc.RadioItems(id='radio_picker',
                   options=[{'label':'Life Expectancy','value':'life'},
                            {'label':'Population','value':'pop'}],
                   value='life'),
    dcc.Graph(id='graph_output')
])

@app.callback(
    Output('graph_output','figure'),
    Input('radio_picker','value')
)
def update_graph(choice):
    if choice == 'life':
        fig = px.bar(df, x='country',y='lifeExp', color='continent',title='Life Expecancy by Country')
    else:
        fig = px.bar(df, x='pop',y='continent', title = 'Population by Continent', orientation = 'h')
        fig.update_layout(transition_duration=500)
    return fig


if __name__ == '__main__':
    app.run(host='localhost',port=8050)