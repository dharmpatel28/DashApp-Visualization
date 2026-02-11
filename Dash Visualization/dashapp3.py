import pandas as pd
import numpy as np
import plotly.graph_objects as go
import dash
from dash import dcc
from dash import html
from dash.dependencies import Input, Output
import plotly.express as px

df = pd.read_csv("E:/coursera files/automobile_sales.csv")

app = dash.Dash(__name__)
app.title = "Automobile Statistics Dashboard"

app.config.suppress_callback_exceptions = True


app.layout = html.Div(children=[html.H1("Automobile Sales Statistics Dashboard", style={'textAlign': 'center', 'color': '#503D36',
                                                                                        'font-size': 26}),

                                # outer division start
                                html.Div([

                                    html.Div([
                                        # html.H2('select year:', style={'margin-right': '2em'}),
                                        dcc.Dropdown(id='dropdown-statistics',
                                                     options=[
                                                         {'label': 'Yearly Statistics',
                                                             'value': 'Yearly Statistics'},
                                                         {'label': 'Recession Statistics',
                                                             'value': 'Recession Statistics'}
                                                     ],
                                                     placeholder='Select a report type',
                                                     value='selected statistics',
                                                     style={
                                                         'padding': '3px', 'fontSize': '20px', 'textAlign': 'center'}
                                                     ),
                                    ]),

                                    html.Div([
                                        dcc.Dropdown(id='select_year', value='select_year',
                                                     options=[{'label': i, 'value': i}
                                                              for i in df['Year'].unique()],
                                                     placeholder='Select year',
                                                     style={
                                                         'padding': '3px', 'fontSize': '20px', 'textAlign': 'center'}
                                                     ),
                                    ]),

                                    html.Div([
                                        html.Div(id='output_container', className='chart', style={
                                                 'display': 'flex'}),
                                    ])

                                ])  # outer division ends

                                ])  # final div


@app.callback(
    Output(component_id='select_year', component_property='disabled'),
    Input(component_id='dropdown-statistics', component_property='value')
)
def update_input_container(selected_statistic):
    if selected_statistic == 'Yearly Statistics':
        return False  # Enable year selector
    else:
        return True   # Disable year selector


@app.callback(
    Output(component_id='output_container', component_property='children'),
    [Input(component_id='dropdown-statistics', component_property='value'),
     Input(component_id='select_year', component_property='value')]
)
def update_output_container(selected_statistics, select_year):

    if selected_statistics == 'Recession Statistics':
        recession_data = df[df['Recession'] == 1]
        return [
            dcc.Graph(figure=px.line(recession_data, x='Date',
                      y='Automobile_Sales', title='Automobile sale during Recession')),
            dcc.Graph(figure=px.line(recession_data, x='Date',
                      y='unemployment_rate', title='Unemployement rate during recession')),
            dcc.Graph(figure=px.line(recession_data, x='Date', y='Advertising_Expenditure',
                      title='Advertising Expenditure during recession')),
            dcc.Graph(figure=px.line(recession_data, x='Date', y='Consumer_Confidence',
                      title='Consumer Confidence during recession')),
        ]

    elif selected_statistics == 'Yearly Statistics' and select_year is not None:
        year_data = df[df['Year'] == select_year]
        return [
            dcc.Graph(figure=px.bar(year_data, x='Month', y='Automobile_Sales',
                      title=f'Automobile sale in {select_year}')),
            dcc.Graph(figure=px.bar(year_data, x='Month', y='unemployment_rate',
                      title=f'unemployment rate in {select_year}')),
            dcc.Graph(figure=px.bar(year_data, x='Month', y='Advertising_Expenditure',
                      title=f'Advertising_Expenditure in {select_year}')),
            dcc.Graph(figure=px.bar(year_data, x='Month', y='Consumer_Confidence',
                      title=f'Consumer_Confidence in {select_year}')),
        ]

    return html.Div("Please select a valid report type and year.")


if __name__ == '__main__':
    app.run(debug=True)
