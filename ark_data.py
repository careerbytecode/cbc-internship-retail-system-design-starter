"""Practice data of the System Design for Retail Internship (CareerByteCode). Plain Python 3, nothing to install, offline.
ARK Stores is a made-up national omnichannel retailer. data/stores.json holds 20 sets, one market per student number.
load(s) = your set; node(S, id), item(S, sku) and stock(S, sku, node) are small lookups used by the day scripts."""
import json, os

ROOT = os.path.dirname(os.path.abspath(__file__))


def all_sets():
    with open(os.path.join(ROOT, "data", "stores.json")) as f:
        return json.load(f)["sets"]


def load(s):
    return all_sets()[max(1, min(20, int(s))) - 1]


def shop(s):
    S = load(s)
    return {"set": S["set"], "biz": S["market"], "city": S["city"], "kind": "omnichannel retailer on Black Friday"}


def node(S, nid):
    return next(n for n in S["nodes"] if n["id"] == nid)


def item(S, sku):
    return next(i for i in S["items"] if i["sku"] == sku)


def stock(S, sku, nid):
    return next(x for x in S["stock"] if x["sku"] == sku and x["node"] == nid)


def stores(S):
    return [n for n in S["nodes"] if n["type"] == "store"]
