"""Read-only shelter dashboard. Start with fictional records until MongoDB is configured."""

from dash import Dash, Input, Output, dash_table, dcc, html
from shelter.records import FIELDS, FILTERS, candidates, client

app = Dash(__name__)
app.layout = html.Main(
    [
        html.H1("Search and Rescue Candidate Locator"),
        html.P(
            "MongoDB · first 500 matches"
            if client is not None
            else "Demo · fictional shelter records"
        ),
        dcc.Dropdown(["All", *FILTERS], "All", id="specialty", clearable=False),
        dash_table.DataTable(
            id="animals",
            columns=[{"name": f.replace("_", " ").title(), "id": f} for f in FIELDS],
            filter_action="native",
            sort_action="native",
            page_size=10,
        ),
    ],
    style={"maxWidth": "1080px", "margin": "4rem auto", "fontFamily": "system-ui"},
)
app.callback(Output("animals", "data"), Input("specialty", "value"))(candidates)
if __name__ == "__main__":
    app.run()
