"""arXiv scraper API: DataGuru Python SDK example.

Runs DataGuru's arXiv APIs and prints the JSON they return:
  - arXiv Paper Details: $0.0022 per successful request ($2.20 per 1,000)
  - arXiv Paper Search: $0.0012 per successful request ($1.20 per 1,000)

Setup:
    pip install -r requirements.txt
    export DATAGURU_API_KEY="your key"   # free credit at https://dashboard.dataguru.cc

Run:
    python examples/sdk_example.py            # every API below
    python examples/sdk_example.py arxiv-paper-details
"""
import json
import sys
from pathlib import Path

from dataguru import DataGuru, DataGuruError

def arxiv_paper_details(dg):
    """arXiv Paper Details: Get an arXiv paper's full record, including abstract, authors, subjects, submission and revision dates, version history, comments, journal reference, DOI, license and PDF, HTML and source links."""
    return dg.call(
        "arxiv-paper-details",
        paper_url="https://arxiv.org/abs/1706.03762",
    )


def arxiv_paper_search(dg):
    """arXiv Paper Search: Search arXiv by keyword and get matching preprints with titles, authors, abstracts, categories, submission and update dates, journal references, DOIs and PDF links."""
    return dg.call(
        "arxiv-paper-search",
        query="attention transformer",
    )


EXAMPLES = {
    "arxiv-paper-details": arxiv_paper_details,
    "arxiv-paper-search": arxiv_paper_search,
}
DEFAULT = ['arxiv-paper-details', 'arxiv-paper-search']


def main(names):
    out = Path("output")
    out.mkdir(exist_ok=True)
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        for name in names:
            data = EXAMPLES[name](dg)
            (out / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
            print(f"{name}: saved output/{name}.json")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or DEFAULT
    unknown = [n for n in names if n not in EXAMPLES]
    if unknown:
        sys.exit(f"Unknown API {unknown}. Choose from: {', '.join(EXAMPLES)}")
    try:
        main(names)
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
