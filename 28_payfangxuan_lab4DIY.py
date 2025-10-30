import dash
from dash import dcc
from dash import html
import plotly.express as px
import pandas as pd
from dash.dependencies import Input, Output

app = dash.Dash(__name__)
df = pd.read_csv('gapminderDataFiveYear.csv')

app.layout = html.Div([
    html.H2('Lab 04 DIY'),
    html.Label('Select a choice'),
    dcc.Dropdown(id='choice_dropdown',
                 options=[
                     {'label':'Choice 1','value':'C1'},
                     {'label':'Choice 2','value':'C2'}
                 ],
                 value='C1'

    ),
    html.Br(),
    dcc.Graph(id='scatter_graph'),
    dcc.Graph(id='bar_graph')

])

@app.callback(
    Output('bar_graph', 'figure'),
    Output('scatter_graph', 'figure'),
    [Input('choice_dropdown', 'value')]
)

def update_figure(choice):
    if choice == 'C1':
        scatter_graph = px.scatter(df, x='pop', y='lifeExp', size = 'pop',color='continent', title = 'Population vs Life Expetancy',)
        bar_graph = {}

    else:
        scatter_graph = {}
        bar_graph = px.bar(df, x='country', y='lifeExp', title = 'life expectancy by country',orientation='h')

    return bar_graph, scatter_graph

if __name__ == '__main__':
    app.run(host='localhost', port=8050)