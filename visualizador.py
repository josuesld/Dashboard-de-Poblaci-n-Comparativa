import dash
from dash import dcc, html
import plotly.express as px
import webbrowser

def iniciar_dashboard(df):
    """Dashboard comparativo de población por país."""
    app = dash.Dash(__name__)
    fig = px.line(df, x="date", y="value", color="country",
                  title="Evolución de la población (World Bank)")

    app.layout = html.Div([
        html.H1("Dashboard de Población Comparativa"),
        dcc.Graph(figure=fig)
    ])

    webbrowser.open("http://127.0.0.1:8050")
    app.run(debug=True)
