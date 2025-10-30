import dash
from dash import dcc
from dash import html


app = dash.Dash(__name__)
app.layout=html.Div([
    dcc.Dropdown(
        options=[
            {'label':'Morning','value':'AM'},
            {'label':'Afternoon','value':'PM'},
            {'label':'Evening','value':'EVE'},
        ],
        value='AM'
    ),
    html.Br(),
    html.Br(),
    html.Hr(),

html.Label('Multi-select Dropdown, select 1 or more locations,'),
dcc.Dropdown(
    options=[
        {'label':'Choa Chu Kang','value':'CCK'},
        {'label':'Bukit Batok','value':'BBK'},
        {'label':'Jurong East','value':'JRE'}
    ],
    value=['CCK','JRE'],
    multi=True
),
html.Br(),
html.Br(),
html.Hr(),

html.Label('Radio Items, Select 1 location.'),
dcc.RadioItems(
    options=[
        {'label':'East Coast Park','Value':'ECP'},
        {'label':'Coney Island','value':'CI'},
        {'label':'Bukit TImah Nature Park','Value':'BKT'}
    ],
    value='ECP'
),
html.Br(),
html.Br(),
html.Hr(),
    html.Label('Checkboxes, select 1 or more hobbies.'),
    dcc.Checklist(
        options=[
            {'label':'Swimming','value':'SWM'},
            {'label':'Badminton','value':'BDM'},
            {'label':'Reading','value':'RDG'}
        ],
        value='RDG'
    ),
    html.Br(),
    html.Br(),
    html.Hr(),

    html.Label('Input some text'),
    dcc.Input(value='Change the text here,',type='text'),
    html.Br(),
    html.Br(),
    html.Hr(),
    html.Label('Slider, slide to select the range'),
    dcc.Slider(
        min=0,
        max=9,
        marks={i:'label{}'.format(i) if i ==1 else str(i) for i in range(1,10)},
    )
])

if __name__ == '__main__':
    app.run(host='localhost',port=8050)
