from dash import Dash, dcc, html
from datetime import date

from dash import Dash,dcc,html
app = Dash()
app.layout = html.Div([
    dcc.Textarea(
        placeholder='Enter the value..',
        value='This is a TextArea component - fangxuanlabsheet2DIY',
        style={'width':'100%'},

    ),
html.Br(),
        dcc.Markdown('''
        #### Dash and Markdown 
        **fangxuan** *labsheet* `2` [diy](http://commonmark.org/help))
    '''),
html.Br(),

    dcc.DatePickerSingle(
        id='date-picker-single',
        date=date(1997, 5, 10)
    ),
])
if __name__ == '__main__':
    app.run(debug=True)