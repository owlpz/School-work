import dash
from dash import dcc
from dash import html
from dash.dependencies import Input, Output
app=dash.Dash(__name__)

app.layout = html.Div([
    dcc.Slider(-5,10,1,value=-3)
])

@app.callback(
    Output(component_id='myoutput', component_property='children'),
    Input(component_id='myinput', component_property='value')
)
def update_output_div(input_value):
    return f'The output: {input_value}'

if __name__ == '__main__':
    app.run(host='localhost',port=8050)