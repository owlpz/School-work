import dash
from dash import dcc
from dash import html
from dash.dependencies import Input,Output
app=dash.Dash(__name__)
app.layout = html.Div[(
    dcc.Input(
        id='number-input',
        type='number',
        value=5
    ),
    html.Table([
        html.Tr([html.Td['x',html.Sup(2)], html.Td(id='output1')]),
        html.Tr([html.Td['x',html.Sup(3)], html.Td(id='output2')]),
        html.Tr([html.Td['2',html.Sup('x')], html.Td(id='output3')]),
        html.Tr([html.Td['3', html.Sup('x')], html.Td(id='output4')]),
        html.Tr([html.Td['x', html.Sup('x')], html.Td(id='output5')])
    ])
)]
@app.callback(
    Output('output1','children'),
    Output('output2','children'),
    Output('output3','children'),
    Output('output4','children'),
    Output('output5','children'),
    Input('number-input','value')
)
def callback_a(Xvalue):
    return Xvalue**2, Xvalue**3, 2**Xvalue, 3**Xvalue, Xvalue**Xvalue

if __name__ == '__main__':
    app.run(host='localhost', port=8050)