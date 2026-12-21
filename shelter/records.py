import json
import os
from pathlib import Path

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
