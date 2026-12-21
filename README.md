# Animal rescue analytics

A Dash adaptation of my CS 340 shelter dashboard. Select a rescue specialty to compare candidates by breed, age and recorded sex. These are classroom filters, not an assessment of an animal’s fitness for service.


## Local run

From the repository root in a Python 3.11+ virtual environment:

```sh
python -m pip install -r requirements.txt
python app.py
```

[Local dashboard](http://127.0.0.1:8050) opens with three fictional dogs when no database is configured.

## Data access

A read-only `MONGODB_URI` enables MongoDB. The optional `MONGODB_DATABASE` and `MONGODB_COLLECTION` settings default to `AAC` and `animals`. Each query projects four fields and returns up to 500 matches. Table filters operate within that result set.

[Selection criteria](shelter/filters.json) · [Original coursework](https://github.com/MarcusBullock22/computer-science-coursework/tree/master/CS-340)

## Code organization

The Dash layout lives in `app.py`. [Record selection](shelter/records.py) applies [specialty filters](shelter/filters.json) to MongoDB or the fictional sample. Branding lives in [assets](assets/).

Run `python -m unittest discover` from the repository root for [offline tests](tests/).
