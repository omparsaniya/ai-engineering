
import dash
from dash import dcc, html
from dash.dependencies import Input, Output
import pandas as pd
import plotly.express as px

# Load the dataset
data = pd.read_csv(
    'https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/d51iMGfp_t0QpO30Lym-dw/automobile-sales.csv'
)

# Initialize the Dash application
app = dash.Dash(__name__)

# List of years
year_list = list(range(1980, 2024))

# Dashboard layout
app.layout = html.Div([
    html.H1(
        "Automobile Sales Statistics Dashboard",
        style={
            'textAlign': 'center',
            'color': '#503D36',
            'fontSize': 28
        }
    ),

    html.Div([
        html.Label("Select Statistics:"),

        dcc.Dropdown(
            id='dropdown-statistics',
            options=[
                {
                    'label': 'Yearly Statistics',
                    'value': 'Yearly Statistics'
                },
                {
                    'label': 'Recession Period Statistics',
                    'value': 'Recession Period Statistics'
                }
            ],
            value='Yearly Statistics',
            placeholder='Select a Report Type',
            style={'width': '80%'}
        )
    ]),

    html.Div([
        dcc.Dropdown(
            id='select-year',
            options=[
                {'label': year, 'value': year}
                for year in year_list
            ],
            value=None,
            placeholder='Select Year',
            style={'width': '80%'}
        )
    ]),

    html.Div(
        id='output-container',
        style={'display': 'block'}
    )
])


# Enable or disable the year dropdown
@app.callback(
    Output('select-year', 'disabled'),
    Input('dropdown-statistics', 'value')
)
def update_input_container(selected_statistics):

    return selected_statistics != 'Yearly Statistics'


# Update dashboard charts
@app.callback(
    Output('output-container', 'children'),
    [
        Input('dropdown-statistics', 'value'),
        Input('select-year', 'value')
    ]
)
def update_output_container(selected_statistics, input_year):

    # ---------------------------------------
    # RECESSION PERIOD STATISTICS
    # ---------------------------------------

    if selected_statistics == 'Recession Period Statistics':

        recession_data = data[data['Recession'] == 1]

        # Chart 1: Average automobile sales by year
        yearly_rec = (
            recession_data.groupby('Year')['Automobile_Sales']
            .mean()
            .reset_index()
        )

        R_chart1 = dcc.Graph(
            figure=px.line(
                yearly_rec,
                x='Year',
                y='Automobile_Sales',
                title='Average Automobile Sales During Recession'
            )
        )

        # Chart 2: Average sales by vehicle type
        average_sales = (
            recession_data.groupby('Vehicle_Type')['Automobile_Sales']
            .mean()
            .reset_index()
        )

        R_chart2 = dcc.Graph(
            figure=px.bar(
                average_sales,
                x='Vehicle_Type',
                y='Automobile_Sales',
                title='Average Sales by Vehicle Type During Recession'
            )
        )

        # Chart 3: Advertising expenditure by vehicle type
        exp_rec = (
            recession_data.groupby('Vehicle_Type')
            ['Advertising_Expenditure']
            .sum()
            .reset_index()
        )

        R_chart3 = dcc.Graph(
            figure=px.pie(
                exp_rec,
                values='Advertising_Expenditure',
                names='Vehicle_Type',
                title='Advertising Expenditure During Recession'
            )
        )

        # Chart 4: Unemployment rate and automobile sales
        unemp_data = (
            recession_data.groupby(
                ['unemployment_rate', 'Vehicle_Type']
            )['Automobile_Sales']
            .mean()
            .reset_index()
        )

        R_chart4 = dcc.Graph(
            figure=px.bar(
                unemp_data,
                x='unemployment_rate',
                y='Automobile_Sales',
                color='Vehicle_Type',
                barmode='group',
                labels={
                    'unemployment_rate': 'Unemployment Rate',
                    'Automobile_Sales': 'Average Automobile Sales'
                },
                title='Unemployment Rate vs Automobile Sales'
            )
        )

        return html.Div([
            html.Div(
                [R_chart1, R_chart2],
                style={
                    'display': 'flex',
                    'flexWrap': 'wrap'
                }
            ),
            html.Div(
                [R_chart3, R_chart4],
                style={
                    'display': 'flex',
                    'flexWrap': 'wrap'
                }
            )
        ])

    # ---------------------------------------
    # YEARLY STATISTICS
    # ---------------------------------------

    elif (
        selected_statistics == 'Yearly Statistics'
        and input_year is not None
    ):

        yearly_data = data[data['Year'] == int(input_year)]

        # Chart 1: Automobile sales over the years
        yas = (
            data.groupby('Year')['Automobile_Sales']
            .mean()
            .reset_index()
        )

        Y_chart1 = dcc.Graph(
            figure=px.line(
                yas,
                x='Year',
                y='Automobile_Sales',
                title='Automobile Sales Over the Years'
            )
        )

        # Chart 2: Monthly automobile sales for selected year
        mas = (
            yearly_data.groupby('Month')['Automobile_Sales']
            .sum()
            .reset_index()
        )

        Y_chart2 = dcc.Graph(
            figure=px.line(
                mas,
                x='Month',
                y='Automobile_Sales',
                title=f'Monthly Automobile Sales in {input_year}'
            )
        )

        # Chart 3: Average sales by vehicle type
        avr_vdata = (
            yearly_data.groupby('Vehicle_Type')['Automobile_Sales']
            .mean()
            .reset_index()
        )

        Y_chart3 = dcc.Graph(
            figure=px.bar(
                avr_vdata,
                x='Vehicle_Type',
                y='Automobile_Sales',
                title=f'Average Sales by Vehicle Type in {input_year}'
            )
        )

        # Chart 4: Advertising expenditure by vehicle type
        exp_data = (
            yearly_data.groupby('Vehicle_Type')
            ['Advertising_Expenditure']
            .sum()
            .reset_index()
        )

        Y_chart4 = dcc.Graph(
            figure=px.pie(
                exp_data,
                values='Advertising_Expenditure',
                names='Vehicle_Type',
                title=f'Advertising Expenditure in {input_year}'
            )
        )

        return html.Div([
            html.Div(
                [Y_chart1, Y_chart2],
                style={
                    'display': 'flex',
                    'flexWrap': 'wrap'
                }
            ),
            html.Div(
                [Y_chart3, Y_chart4],
                style={
                    'display': 'flex',
                    'flexWrap': 'wrap'
                }
            )
        ])

    return html.Div("Please select a report and year.")


# Run the application
if __name__ == '__main__':
    app.run(debug=True)

