import dash
from dash import dcc
from dash import html
from dash.dependencies import Input,Output
app = dash.Dash(__name__)
app.layout=html.Div([
    html.H4("Choose a slot from the dropdown list:"),
    dcc.Dropdown(
        id='demo-dropdown',
        options=[
            {'label':'Morning','value':'Morning'},
            {'label':'Afternoon','value':'Afternoon'},
            {'label':'Evening','value':'Evening'}
        ],
        value='Morning'
    ),
    html.Hr(),
    html.Div(id='dd-output-dropdown')
])

@app.callback(
    Output('dd-output-dropdown', 'children'),
    Input('demo-dropdown', 'value')
)
def update_output(selected_value):
    return f'Thank you! You have selected the {selected_value} slot!'
if __name__ == '__main__':
    app.run(host='localhost',port=8050)