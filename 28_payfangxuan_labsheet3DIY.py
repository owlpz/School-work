import plotly.express as px
import pandas as pd
import dash
from dash import dcc
from dash import html
from dash.dependencies import Input, Output
from plotly.graph_objs.layout import yaxis

app=dash.Dash(__name__)
df = pd.read_csv('gapminderDataFiveYear.csv')

app.layout = html.Div([
    dcc.Dropdown(
        id='category-dropdown',
        options=[{'label':c,'value':c}for c in df['continent'].unique()],
        value=df['continent'].unique()[0],
        clearable=False),
    dcc.Graph(id='bar-chart')
])

@app.callback(
    Output('bar-chart','figure'),
    Input('category-dropdown','value'),
)
def  update_graph(selected_category):
    filtered_df = df[df['continent'] == selected_category]
    fig = px.bar(filtered_df, x='pop', y='country',orientation='h',title='Labsheet3DIY')
    return fig
if __name__ == '__main__':
    app.run(host='localhost', port=8050)