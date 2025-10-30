import pandas as pd
import dash
import plotly.express as px
from dash import dcc, html
import dash_bootstrap_components as dbc
from dash.dependencies import Output, Input
from datetime import date
import datetime

df_orders = pd.read_csv('OrdersSmaller.csv')
df_orders['Order Date'] = pd.to_datetime(df_orders['Order Date'], format='%d/%m/%Y')
df_orders['Ship Date'] = pd.to_datetime(df_orders['Ship Date'], format='%d/%m/%Y')

df_orders['Profit'] = df_orders['Profit'].str.replace('$', '', regex=False).str.replace(',', '', regex=False)
df_orders['Profit'] = pd.to_numeric(df_orders['Profit'])

df_orders['Sales'] = df_orders['Sales'].str.replace('$', '', regex=False).str.replace(',', '', regex=False)
df_orders['Sales'] = pd.to_numeric(df_orders['Sales'])

app = dash.Dash(__name__, external_stylesheets=[dbc.themes.SKETCHY])

app.layout = dbc.Container([
    dbc.Row([
        dbc.Col([
            html.Img(src=app.get_asset_url('Logo.png'), alt='dashlogo', style={'width': '100px'})
        ], width=2),
        dbc.Col([
            dcc.DatePickerSingle(
                id='my_start_date',
                display_format='YYYY-MM-DD',
                date=date(2015, 12, 1)
            ),
        ], width=4),
        dbc.Col([
            html.H1('Sales & Profit Dashboard', style={'textAlign': 'center'})
        ], width=4),
        dbc.Col([
            html.Div(id='latest_timestamp', style={'padding':'20px'}),
            dcc.Interval(
                id='interval_component',
                interval=10*1000,
                n_intervals=0
            )
        ], width=2)
    ], className='mb-2 mt-2'),

    dbc.Row([
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H6('Total Sales'),
                    html.H2(id='card_TotalSales', children='000')
                ], style={'textAlign': 'center'})
            ])
        ], width=3),

        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H6('Total Profit'),
                    html.H2(id='card_TotalProfit', children='000')
                ], style={'textAlign': 'center'})
            ])
        ], width=3),

        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H6('Total Quantity'),
                    html.H2(id='card_TotalQuantity', children='000')
                ], style={'textAlign': 'center'})
            ])
        ], width=3),

        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H6('Customer Count'),
                    html.H2(id='card_TotalCustomer', children='000')
                ], style={'textAlign': 'center'})
            ])
        ], width=3),
    ], className='mb-4'),

    dbc.Row([
        dbc.Col([
            dcc.Graph(id='chart1')
        ], width=6),
        dbc.Col([
            dcc.Graph(id='chart2')
        ], width=6),
    ], className='mb-2 mt-2')
])

@app.callback(
    Output('card_TotalSales', 'children'),
    Output('card_TotalProfit', 'children'),
    Output('card_TotalQuantity', 'children'),
    Output('card_TotalCustomer', 'children'),
    Input('my_start_date', 'date'),
)
def update_cards(start_date):
    mask = (df_orders['Order Date'] >= start_date)
    df2 = df_orders.loc[mask]
    total_sales = f"${df2['Sales'].sum():,.2f}"
    total_profit = f"${df2['Profit'].sum():,.2f}"
    total_quantity = df2['Quantity'].sum()
    total_customer = df2['Customer ID'].nunique()
    return total_sales, total_profit, total_quantity, total_customer
@app.callback(
    Output('latest_timestamp','children'),
    Input('interval_component', 'n_intervals'),
)
def update_latest_timestamp(interval):
    return hmtl.Span(f'Last update: {datetime.datetime.now()}')
@app.callback(
    Output('chart1', 'figure'),
    Output('chart2', 'figure'),
    Input('my_start_date', 'date'),
)
def update_charts(start_date):
    mask = (df_orders['Order Date'] >= start_date)
    df2 = df_orders.loc[mask]
    fig_1 = px.histogram(df2, x='Order Date', y='Sales', title='Sales by Order Date')
    fig_2 = px.histogram(df2, x='Category', y='Quantity', title='Category Quantity',
                         color='Category', barmode='group')
    return fig_1, fig_2

if __name__ == '__main__':
    app.run(host='localhost', port=8050)
