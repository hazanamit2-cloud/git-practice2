import dash
from dash import html, dcc, Input, Output
import plotly.express as px
import pandas as pd

# יצירת דאטה פריימ דוגמא
df = px.data.iris()

# יצירת אפליקציית Dash
app = dash.Dash(__name__)

app.layout = html.Div([
    html.H1("דאשבורד אינטרקטיבי לדוגמא", style={'textAlign': 'center'}),
    dcc.Dropdown(
        id='feature-x',
        options=[{'label': col, 'value': col} for col in df.columns if df[col].dtype != 'object'],
        value='sepal_width',
        clearable=False
    ),
    dcc.Dropdown(
        id='feature-y',
        options=[{'label': col, 'value': col} for col in df.columns if df[col].dtype != 'object'],
        value='sepal_length',
        clearable=False
    ),
    dcc.Graph(id='scatter-plot'),
    html.Div(id='output-text', style={'marginTop': 30, 'fontSize': 18})
])

@app.callback(
    Output('scatter-plot', 'figure'),
    Output('output-text', 'children'),
    Input('feature-x', 'value'),
    Input('feature-y', 'value')
)
def update_graph(x_col, y_col):
    fig = px.scatter(df, x=x_col, y=y_col, color='species', title=f'{x_col} לעומת {y_col}')
    text = f"גרף פיזור בין {x_col} ל-{y_col}, מחולק לפי מין."
    return fig, text

if __name__ == '__main__':
    app.run_server(debug=True)