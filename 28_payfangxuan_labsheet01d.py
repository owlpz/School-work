import pandas as pd
import dash
from dash import html

app = dash.Dash(__name__)

df = pd.read_csv('data.csv')

def generate_table(dataframe,max_rows=15):
    return html.Table([
        html.Thread(
            html.Tr([html.Th(co) for col in dataframe.columns])
        ),
        html.Tbody([
            html.Tr([html.Td(dataframe[col]) for col in dataframe.columns
                     ]) for i in range(min(len(dataframe), max_rows))
        ])
    ])

app.layout = html.Div([
    html.H3(children ='Consumption of paper and paperboard in selected countries worldwide 2018'),
    generate_table(df)
])

if __name__ == '__main__':
    app.run(host ='localhost', port = 8050)