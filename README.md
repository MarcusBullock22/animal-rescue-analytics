# Animal rescue analytics

A Dash adaptation of my CS 340 shelter dashboard. Select a rescue specialty to compare candidates by breed, age and recorded sex. These are classroom filters, not an assessment of an animal’s fitness for service.

## Local demo

Use Python 3.11+ in a virtual environment. Run `python -m pip install -r requirements.txt`, then `python app.py`. Open http://127.0.0.1:8050. The three sample dogs are fictional.

To query a real collection, supply a read-only `MONGODB_URI` as an environment variable. Optional `MONGODB_DATABASE` and `MONGODB_COLLECTION` default to AAC and animals. The app requests only four fields and shows up to 500 matches. The table's text filters apply within those results.

[Review the original selection criteria](filters.json). The academic report and original notebook remain in the coursework history. This version replaces the missing database adapter and removes the unfinished geocoding example.
