"""Compare two local, fictional storefronts. Standard library, Python 3.10+."""
import json
import re
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).parent / "fixtures"


class Catalog(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "a" and (a.get("class") == "product" or "data-sku" in a):
            name = a["href"]
            if not re.fullmatch(r"[a-z]+\.html", name):
                raise ValueError("Only local fixture pages are supported")
            if name not in self.links:
                self.links.append(name)


class Detail(HTMLParser):
    def __init__(self):
        super().__init__()
        self.fields = {}
        self.key = self.tag = ""

    def handle_starttag(self, tag, attrs):
        self.tag = tag
        a = dict(attrs)
        if tag == "meta" and a.get("itemprop"):
            self.fields[a["itemprop"]] = a["content"]

    def handle_data(self, data):
        if self.tag == "dt":
            self.key = data.strip().lower()
        elif self.tag == "dd":
            self.fields[self.key] = data.strip()

    def handle_endtag(self, tag):
        self.tag = ""


def rupees(text):
    match = re.fullmatch(r"(?:Rs\. )?([0-9]{1,3}(?:,[0-9]{3})*|[0-9]+)(?: PKR)?", text)
    if not match:
        raise ValueError("Expected whole rupees")
    return int(match[1].replace(",", ""))


def offers(folder):
    catalog = Catalog()
    catalog.feed((folder / "index.html").read_text(encoding="utf8"))
    for name in catalog.links:
        detail = Detail()
        detail.feed((folder / name).read_text(encoding="utf8"))
        item = detail.fields
        code = item.get("model") or item["sku"]
        price = rupees(item["price"])
        delivery = rupees(item.get("delivery", item.get("shipping", "")))
        yield dict(store=folder.name, source=folder.name + "/" + name,
                   raw_code=code, model=re.sub("[- ]", "", code.upper()),
                   price=price, delivery=delivery, total=price + delivery,
                   warranty=item.get("warranty"))


def compare(model="BM20", root=ROOT):
    rows = [o for store in ("arc", "elm") for o in offers(root / store)
            if o["model"] == model]
    return sorted(rows, key=lambda r: (r["total"], r["store"]))


if __name__ == "__main__":
    print(json.dumps(compare(), indent=2))
