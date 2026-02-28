from dash import Dash, html, dcc
import pandas as pd

app = Dash(__name__)

app.layout = html.Div(children=[
    html.Div(
        id="title-div",
        children=[
            html.H1("Stock Market Analysis Dashboard")
        ]
    )

])

if __name__ == '__main__':
    app.run(debug=True)