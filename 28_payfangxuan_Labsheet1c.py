import plotly.express as px
import pandas as pd
import dash
from dash import dcc
from dash import html

app = dash.Dash(__name__)

df = px.data.iris()
fig = px.scatter(df, x="sepal_width", y="sepal_length")

app.layout = html.Div(children=[
    html.H1(children=[
        html.H1(children="Iris data"),
        html.Div(children='''
                 Using Dash to display graph on web
        '''),
        dcc.Graph(
            id='iris_example',
            figure=fig
        )
    ])
])
if __name__ == '__main__':
    app.run(host='localhost', port=8050)