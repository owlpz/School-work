import dash
from dash import dcc, html, Output, Input
import plotly
import random
import plotly.graph_objs as go
from collections import deque

x = deque(maxlen=20)
x.append(1)
y = deque(maxlen=20)
y.append(1)

app.layout = html.Div([
    dcc.Graph(id='live_graph', animate = True),
    dcc.Interval(
        id='graph_update',
        interval=5 * 1000,
        n_intervals=0
    ),
])
@app.callback(
    Output('live_update', 'figure'),
    Input('graph_update', 'n_intervals')
)
def update_graph(interval):
    x.append(x[-1] + 1)
    y.append(y[-1] + y[-1] * random.uniform(-0.1, 0.1))
    data = go.Scatter(
        name='Scatter',
        x=list(x),
        y=list(y),
        mode='lines+markers')

    return {'data': [data],
        'layout': go.Layout(xaxis=dict(range=[min(x), max(x)]),
                            yaxis=dict(range=[min(y), max(y)]))}

if __name__ == '__main__':
    app.run(host='localhost',port=8050)