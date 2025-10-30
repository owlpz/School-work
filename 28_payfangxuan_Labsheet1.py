import plotly.express as px
import pandas as pd
import dash
from dash import dcc
from dash import html
app = dash.Dash(__name__)
df= pd.DataFrame ({
    "Flower":["Roses", "Tulips", "Orchids", "Roses", "Tulips", "Orchids", "Roses", "Tulips", "Orchids"],
    "Price":[2,8,4,3,6,2,2,3,1],
    "Country":["MY","MY","MY","IN","IN","IN","CN","CN","CN"]

})

fig = px.bar(df, x="Flower", y="Price", color="Country",barmode="group")
app.layout = html.Div(children=[
    html.H1(children=[
        html.H1(children="Flower Prices"),
        html.Div(children='''
                 Using Dash to display graph on web
        '''),

        dcc.Graph(
            id='flower_example',
            figure=fig
        )
    ])
])

if __name__ == '__main__':
    app.run(host='localhost', port=8050)