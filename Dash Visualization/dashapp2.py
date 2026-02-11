import pandas as pd
import numpy as np
import plotly.graph_objects as go
import dash
from dash import dcc
from dash import html
from dash.dependencies import Input, Output
import plotly.express as px

df = pd.read_csv("E:/coursera files/Historical_Wildfires.csv")

app = dash.Dash(__name__)

app.config.suppress_callback_exceptions = True

# used for the names of the months
df['Month'] = pd.to_datetime(df['Date']).dt.month_name()
df['Year'] = pd.to_datetime(df['Date']).dt.year

app.layout = html.Div(children=[html.H1("Australia Wildfire Dashboard",
                                        style={'textAlign': 'center', 'color': '#503D36',
                                'font-size': 26}),

         #outer division starts
        html.Div([
                                 
                                html.Div([
                                    html.H2('Select Region:', style={'margin-right': '2em'}),

                                    dcc.RadioItems([{"label":"New South Wales","value": "NSW"},
                                    {"label":"Northern Territory","value": "NT"},
                                    {"label":"Queensland","value": "QL"},
                                    {"label":"South Australia","value": "SA"},
                                    {"label":"Tasmania","value": "TA"},
                                    {"label":"Victoria","value": "VI"},
                                    {"label":"Western Australia","value": "WA"}], "NSW", id='region', inline=True)
                                ]),

                                html.Div([
                                    html.H2('Select year:', style={'margin-right': '2em'}),

                                    dcc.Dropdown(df.Year.unique(), value=2005, id='year')
                                ]),

                                html.Div([
                                    html.Div([], id='plot1'),
                                    html.Div([ ], id='plot2')
                                ], style={'display': 'flex'}),
            ])#outer division ends
])

@app.callback([Output(component_id='plot1', component_property='children'),
               Output(component_id='plot2', component_property='children')],
               [Input(component_id='region', component_property='value'),
                Input(component_id='year', component_property='value')])

def region_year_display(input_region,input_year):
    region_data = df[df['Region']==input_region]
    year_data= region_data[region_data['Year']==input_year]

    estimated_area = year_data.groupby('Month')['Estimated_fire_area'].mean().reset_index()
    result1 = px.pie(estimated_area, values='Estimated_fire_area', names='Month', title="{} : Monthly Average Estimated Fire Area in year {}".format(input_region,input_year))


    veg_data = year_data.groupby('Month')['Count'].mean().reset_index()
    result2 = px.bar(veg_data, x='Month', y='Count', title='{} : Average Count of Pixels for Presumed Vegetation Fires in year {}'.format(input_region,input_year))

    return [dcc.Graph(figure=result1),
        dcc.Graph(figure=result2)]

if __name__ == '__main__':
    app.run()