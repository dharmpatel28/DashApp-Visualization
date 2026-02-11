import pandas as pd
import numpy as np
import plotly.graph_objects as go
import dash
from dash import dcc
from dash import html
from dash.dependencies import Input, Output
import plotly.express as px

url = "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBM-DS0321EN-SkillsNetwork/datasets/spacex_launch_dash.csv"
df = pd.read_csv(url)
# df.to_csv("E:/coursera files/falcon.csv")

app = dash.Dash(__name__)
app.title = "Falcon 9 Launch Site"

min_payload = df['Payload Mass (kg)'].min()
max_payload= df['Payload Mass (kg)'].max()

app.layout = html.Div(children=[html.H1("Falcon 9 Launch Site", style={'textAlign': 'center', 'color': '#503D36',
                                                                       'font-size': 26}),

                                # outer division
                                html.Div([

                                    html.Div([
                                        dcc.Dropdown(id='site-dropdown',

                                                     options=[{'label': 'All Sites', 'value': 'ALL'}] + [
                                                        {'label': i, 'value': i} for i in df['Launch Site'].unique()
                                                     ],

                                                     value='ALL',
                                                     placeholder="Select Site",
                                                     searchable=True

                                                     ),
                                    ]),
                                    html.Div([
                                        
                                        dcc.RangeSlider(id='payload-slider',
                                                        min=min_payload,
                                                        max=max_payload,
                                                        step=1000,
                                                        marks={int(min_payload): str(int(min_payload)),
                                                               int(max_payload): str(int(max_payload))},
                                                        value=[
                                                            min_payload, max_payload]
                                                        ),

                                    ]),

                                    html.Div([
                                        html.Div([], id='plot1'),
                                        html.Div([], id='plot2')

                                    ]),

                                ])  # outer division


                                ])


@app.callback(
    Output(component_id='plot1', component_property='children'),
    [Input(component_id='site-dropdown', component_property='value'),
     Input(component_id='payload-slider', component_property='value')]
)
def get_pie_chart(entered_site, payload_range):

    if entered_site == 'ALL':

        site_counts = df['Launch Site'].value_counts().reset_index()
        site_counts.columns = ['Launch Site', 'Count']
        return [
            dcc.Graph(figure=px.pie(site_counts, values='Count', names='Launch Site',
                                    title='Total Launches by Site'))]

    else:
        if entered_site in df['Launch Site'].unique():
            filtered_df = df[df['Launch Site'] == entered_site]
            count = len(filtered_df)

            fig = px.pie(
                names=[entered_site, 'Other'],
                values=[count, len(df) - count],
                title=f'Total Launches for site: {entered_site}'
            )
            return [dcc.Graph(figure=fig)]
        
@app.callback(
    Output(component_id='plot2', component_property='children'),
    [Input(component_id='site-dropdown', component_property='value'),
     Input(component_id='payload-slider', component_property='value')]
)
def update_scatter_chart(entered_site, payload_range):
    # Extract payload range
    low, high = payload_range

    # Filter data within payload range
    filtered_df = df[(df['Payload Mass (kg)'] >= low) & (df['Payload Mass (kg)'] <= high)]

    # If ALL sites are selected
    if entered_site == 'ALL':
        title = "Correlation between Payload and Outcome for All Sites"
        fig = px.scatter(
            filtered_df,
            x='Payload Mass (kg)',
            y='class',
            color='Booster Version Category',
            title=title,
            hover_data=['Launch Site']
        )
    else:
        # Filter for the specific site
        filtered_df = filtered_df[filtered_df['Launch Site'] == entered_site]
        title = f"Correlation between Payload and Outcome for {entered_site}"
        fig = px.scatter(
            filtered_df,
            x='Payload Mass (kg)',
            y='class',
            color='Booster Version Category',
            title=title,
            hover_data=['Launch Site']
        )

    return [dcc.Graph(figure=fig)]



if __name__ == '__main__':
    app.run(debug=True)
