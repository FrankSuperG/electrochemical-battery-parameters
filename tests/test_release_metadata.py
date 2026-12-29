"""Keep the public release summary in step with the underlying catalog."""
import csv
import json
from collections import Counter
from pathlib import Path

from ebp import Catalog, __version__

ROOT = Path(__file__).resolve().parents[1]


def test_catalog_summary_and_citation():
    catalog = Catalog()
    zenodo = json.loads((ROOT / ".zenodo.json").read_text(encoding="utf-8"))
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    cff = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
    assert catalog.document["release"] == zenodo["version"] == __version__
    assert f"version: {__version__}" in cff.splitlines()
    assert f"Version {__version__}" in readme
    assert zenodo["title"] in cff
    for doc in (readme, cff, zenodo["description"]):
        assert "1252326N" in doc and "FWO" in doc

    curves = [c.record for c in catalog.search()]
    kinds = Counter(c["measurement"] for c in curves)
    categories = Counter(p["category"] for p in catalog.parameters)
    with (ROOT / "data/full-cell/files.csv").open(encoding="utf-8-sig", newline="") as stream:
        locators = sum(1 for _ in csv.DictReader(stream))
    for label in (
        f"{len(catalog.cells)} cell or study packages",
        f"{len(curves)} records across {len({c['material'] for c in curves})} material labels",
        f"{kinds['pseudo_ocp']} measured pseudo-OCP branches",
        f"{kinds['literature_table']} published tables or fits",
        f"{kinds['literature_formula']} expressions",
        f"{kinds['model_ocp']} modeled OCPn tables",
        f"{len(catalog.parameters):,} non-OCP records",
        f"{len(catalog.parameters) - categories['diffusion'] - categories['kinetics']} records covering",
        f"{len(catalog.full_cell_tests)} packaged full-cell",
        f"{locators} file or archive locations across {len(catalog.external_datasets)} external sources",
    ):
        assert label in readme, label
    for category, label in (("diffusion", "Diffusion"), ("kinetics", "Reaction kinetics")):
        cells = {p["cell_id"] for p in catalog.parameters if p["category"] == category}
        assert f"| {label} | {categories[category]} records across {len(cells)} packages" in readme
