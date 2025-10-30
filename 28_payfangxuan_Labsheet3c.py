import plotly.express as px
import pandas as pd
import dash
from dash import dcc
from dash import html
from dash.dependencies import Input, Output

app=dash.Dash(__name__)
df = pd.read_csv('gapminderDataFiveYear.csv')
features = ['year','pop','lifeExp','gdpPercap']

app.layout = html.Div([
    html.H2('Multiple Inputs Example'),
    html.Hr(),
    html.Div([
        dcc.Dropdown(
            id='xaxis-column',
            options=[{'label':x,'value':x} for x in features],
            value='year',
            multi=False
        )
    ],style={'width':'48%','display':'inline-block'}),
    html.Div([
        dcc.Dropdown(
            id='yaxis-column',
            options=[{'label':x,'value':x} for x in features],
            value='pop',
            multi=False
        )
    ], style={'width':'48%','float':'right','display':'inline-block'}),
    html.Hr(),
    dcc.Graph(id='graph_output')
])

@app.callback(
    Output('graph_output','figure'),
    Input('xaxis-column','value'),
    Input('yaxis-column','value')
)
def  update_graph(xaxis_col_name, yaxis_col_name):
    fig=px.scatter(df, x=xaxis_col_name,y=yaxis_col_name,log_x=True,size_max=55)
    fig.update_layout(transition_duration=500)
    return fig
if __name__ == '__main__':
    app.run(host='localhost', port=8050)