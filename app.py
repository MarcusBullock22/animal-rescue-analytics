"""Read-only shelter dashboard. Start with fictional records until MongoDB is configured."""

import json
import os
from pathlib import Path

from dash import Dash, Input, Output, dash_table, dcc, html
from pymongo import MongoClient

FILTERS = json.loads(Path(__file__).with_name("filters.json").read_text())
FIELDS = ["name", "breed", "sex_upon_outcome", "age_upon_outcome_in_weeks"]
SAMPLE = [
    dict(zip(FIELDS, [name, breed, "Intact " + sex, age], strict=True))
    for name, breed, sex, age in [
        ("River", "Newfoundland", "Female", 72),
        ("Scout", "Alaskan Malamute", "Male", 90),
        ("Bailey", "Bloodhound", "Male", 157),
    ]
]
client = (
    MongoClient(os.environ["MONGODB_URI"], serverSelectionTimeoutMS=5000)
    if os.getenv("MONGODB_URI")
    else None
)


def candidates(specialty):
    query = FILTERS.get(specialty, {})
    if client is not None:
        collection = client[os.getenv("MONGODB_DATABASE", "AAC")][
            os.getenv("MONGODB_COLLECTION", "animals")
        ]
        return list(
            collection.find(query, {"_id": 0, **dict.fromkeys(FIELDS, 1)}).limit(500)
        )
    if not query:
        return SAMPLE
    age = query["age_upon_outcome_in_weeks"]
    return [
        d
        for d in SAMPLE
        if d["breed"] in query["breed"]["$in"]
        and d["sex_upon_outcome"] == query["sex_upon_outcome"]
        and age["$gte"] <= d["age_upon_outcome_in_weeks"] <= age["$lte"]
    ]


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
