import dash
from dash import html, dcc
import requests

app = dash.Dash(__name__)

app.layout = html.Div([
    html.H1("IoT Sensor Dashboard"),
    dcc.Interval(id="interval", interval=2000),
    html.Div(id="data-display")
])

@app.callback(
    dash.Output("data-display", "children"),
    dash.Input("interval", "n_intervals")
)
def update(n):
    try:
        r = requests.get("http://backend:8000/data")
        data = r.json()
        return [html.P(f"{d['topic']}: {d['message']}") for d in data]
    except:
        return "Backend not reachable"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8050)

