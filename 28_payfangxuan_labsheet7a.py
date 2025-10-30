import dash
from dash import dcc,html,Output,Input
import datetime

app = dash.Dash(__name__)
app.layout = html.Div([
    html.Div(id='latest_timestamp', style={"padding":"20px"}),
    dcc.Interval(
        id='interval-component',
        interval=1*1000,
        n_intervals=0
    ),
])

app.callback(
    Output('latest_timestamp', 'children'),
    [Input('interval-component', 'n_intervals')],
)
def update_timestamp (interval):
    return html.Span (f"Update interval: {interval}, Last Updated {datetime.datetime.now()}")

if __name__ == '__main__':
    app.run(host='localhost',port=8050)