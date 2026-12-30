# arXiv Scraper API

Scrape arXiv with a JSON API. This repo has working Python examples for DataGuru's arXiv scraper APIs: arXiv Paper Details and arXiv Paper Search.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0008 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## arXiv APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [arXiv Paper Details](#arxiv-paper-details) | Get an arXiv paper's full record, including abstract, authors, subjects, submission and revision dates, version history, comments, journal reference, DOI, license and PDF, HTML and source links. | $0.0008 | [https://dataguru.cc/apis/arxiv-paper-details/](https://dataguru.cc/apis/arxiv-paper-details/) |
| [arXiv Paper Search](#arxiv-paper-search) | Search arXiv by keyword and get matching preprints with titles, authors, abstracts, categories, submission and update dates, journal references, DOIs and PDF links. | $0.0008 | [https://dataguru.cc/apis/arxiv-paper-search/](https://dataguru.cc/apis/arxiv-paper-search/) |

## Quick start

1. Create a free account and an API key at [dashboard.dataguru.cc](https://dashboard.dataguru.cc).
2. Install and run:

```bash
git clone https://github.com/dataguru-cc/arxiv-scraper-api.git
cd arxiv-scraper-api
pip install -r requirements.txt
export DATAGURU_API_KEY="your key"
python examples/sdk_example.py arxiv-paper-details
```

## Examples

Every example covers all 2 arXiv APIs. Pass an API name to run just one; with no name each script runs them all, and each call is billed at the price above.

| File | Style | Run |
| --- | --- | --- |
| [`examples/sdk_example.py`](examples/sdk_example.py) | [DataGuru Python SDK](https://github.com/dataguru-cc/dataguru-python) (`pip install dataguru-sdk`), one function per API, saves JSON to `output/` | `python examples/sdk_example.py` |
| [`examples/requests_example.py`](examples/requests_example.py) | Plain `requests`, synchronous | `python examples/requests_example.py` |
| [`examples/async_example.py`](examples/async_example.py) | `asyncio` + `httpx`, concurrent with a limit | `python examples/async_example.py` |
| [`examples/scrapy_spider.py`](examples/scrapy_spider.py) | Scrapy spider, items to JSON/CSV | `scrapy runspider examples/scrapy_spider.py -O arxiv.json` |

All requests use the header `Authorization: Api-Key YOUR_API_KEY`. Errors return `{"success": false, "error": {"code", "message", "request_id"}}`, with HTTP 402 when the balance runs out and 429 (with `Retry-After`) when rate limited. Failed requests are not charged.

## API reference

### arXiv Paper Details

Get an arXiv paper's full record, including abstract, authors, subjects, submission and revision dates, version history, comments, journal reference, DOI, license and PDF, HTML and source links.

- Endpoint: `POST https://api.dataguru.cc/api/v1/arxiv/papers/details`
- Price: $0.0008 per successful request ($0.80 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/arxiv-paper-details/
- Documentation: https://dataguru.cc/documentation/arxiv-paper-details/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `paper_url` | string | yes | arXiv paper URL (e.g. https://arxiv.org/abs/1706.03762 or a /pdf/ link) or an arXiv id such as 1706.03762 or hep-th/9901001. |

**Response fields:** `arxiv_id`, `version`, `latest_version`, `title`, `abstract`, `authors`, `submitter`, `published`, `updated`, `primary_category`, `categories`, `subjects`, `comment`, `journal_ref`, `report_number`, `msc_class`, `acm_class`, `doi`, `doi_url`, `arxiv_doi`, `license`, `versions`, `url`, `pdf_url`, `html_url`, `source_url`, `error`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/arxiv/papers/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"paper_url": "https://arxiv.org/abs/1706.03762"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "arxiv_id": "hep-th/9711200",
  "version": "v3",
  "latest_version": "v3",
  "title": "The Large N Limit of Superconformal Field Theories and Supergravity",
  "abstract": "We show that the large $N$ limit of certain conformal field theories in various dimensions include in their Hilbert space a sector describing supergravity on the product of Anti-deSitter spacetimes, spheres and other compact manifolds. This is shown by taking some branes in the full M/string theory and then taking a low energy limit where the field theory on the brane decouples from the bulk. We…",
  "authors": [
    {
      "name": "Juan M. Maldacena",
      "affiliations": []
    }
  ],
  "submitter": "Juan Maldacena",
  "published": "1997-11-27T23:53:13Z",
  "updated": "1998-01-22T15:42:41Z",
  "primary_category": "hep-th",
  "categories": [
    "hep-th"
  ],
  "subjects": [
    {
      "name": "High Energy Physics - Theory",
      "code": "hep-th"
    }
  ],
  "comment": "20 pages, harvmac, v2: section on AdS_2 corrected, references added, v3: More references and a sign in eqns 2.8 and 2.9 corrected",
  "journal_ref": "Adv.Theor.Math.Phys.2:231-252,1998",
  "report_number": "HUTP-98/A097",
  "msc_class": "",
  "acm_class": "",
  "doi": "10.1023/A:1026654312961",
  "doi_url": "https://doi.org/10.1023/A:1026654312961",
  "arxiv_doi": "10.48550/arXiv.hep-th/9711200",
  "license": "http://arxiv.org/licenses/assumed-1991-2003/",
  "versions": [
    {
      "version": "v1",
      "date": "1997-11-27T23:53:13Z",
      "size": "22 KB"
    },
    {
      "version": "v2",
      "date": "1997-12-08T18:59:11Z",
      "size": "23 KB"
    },
    {
      "version": "v3",
      "date": "1998-01-22T15:42:41Z",
      "size": "23 KB"
    }
  ],
  "url": "https://arxiv.org/abs/hep-th/9711200",
  "pdf_url": "https://arxiv.org/pdf/hep-th/9711200",
  "html_url": "",
  "source_url": "https://arxiv.org/src/hep-th/9711200",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "arXiv Paper Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### arXiv Paper Search

Search arXiv by keyword and get matching preprints with titles, authors, abstracts, categories, submission and update dates, journal references, DOIs and PDF links.

- Endpoint: `POST https://api.dataguru.cc/api/v1/arxiv/papers/search`
- Price: $0.0008 per successful request ($0.80 per 1,000)
- Rate limit: 100 requests/minute
- Page and live playground: https://dataguru.cc/apis/arxiv-paper-search/
- Documentation: https://dataguru.cc/documentation/arxiv-paper-search/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `category` | string | no | Only return papers in this arXiv category, e.g. cs.CL, math.CO, hep-th or astro-ph.GA. |
| `limit` | integer | no | Maximum number of results to return (1-100). Default: `20`. |
| `page` | integer | no | Results page (each page holds up to `limit` results). Default: `1`. |
| `query` | string | yes | Search keywords, e.g. "attention transformer", or an arXiv query such as "ti:transformer AND au:vaswani". |
| `sort` | string | no | Result order - relevance (best match first), date (newest submissions first) or updated (most recently revised first). Default: `relevance`. Allowed: `relevance`, `date`, `updated`. |

**Response fields:** `query`, `search_query`, `category`, `sort`, `page`, `total_results`, `returned_results`, `results`, `error`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/arxiv/papers/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "attention transformer"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "query": "graph neural networks",
  "search_query": "(all:graph AND all:neural AND all:networks) AND cat:cs.LG",
  "category": "cs.LG",
  "sort": "relevance",
  "page": 1,
  "total_results": 12348,
  "returned_results": 20,
  "results": [
    {
      "arxiv_id": "2206.13211",
      "version": "v2",
      "title": "Modern graph neural networks do worse than classical greedy algorithms in solving combinatorial optimization problems like maximum independent set",
      "abstract": "The recent work ``Combinatorial Optimization with Physics-Inspired Graph Neural Networks'' [Nat Mach Intell 4 (2022) 367] introduces a physics-inspired unsupervised Graph Neural Network (GNN) to solve combinatorial optimization problems on sparse graphs. To test the performances of these GNNs, the authors of the work show numerical results for two fundamental problems: maximum cut and maximum…",
      "authors": [
        "Maria Chiara Angelini",
        "Federico Ricci-Tersenghi"
      ],
      "published": "2022-06-27T11:54:01Z",
      "updated": "2023-01-02T21:41:14Z",
      "primary_category": "cs.LG",
      "categories": [
        "cs.LG",
        "cond-mat.dis-nn",
        "cs.AI",
        "math.OC"
      ],
      "comment": "Comment to \"Combinatorial Optimization with Physics-Inspired Graph Neural Networks'' [Nat Mach Intell 4 (2022) 367] https://www.nature.com/articles/s42256-022-00468-6",
      "journal_ref": "Nature Machine Intelligence (2022)",
      "doi": "10.1038/s42256-022-00589-y",
      "doi_url": "https://doi.org/10.1038/s42256-022-00589-y",
      "url": "https://arxiv.org/abs/2206.13211",
      "pdf_url": "https://arxiv.org/pdf/2206.13211v2"
    },
    {
      "arxiv_id": "2008.12578",
      "version": "v2",
      "title": "Graph Convolutional Neural Networks with Node Transition Probability-based Message Passing and DropNode Regularization",
      "abstract": "Graph convolutional neural networks (GCNNs) have received much attention recently, owing to their capability in handling graph-structured data. Among the existing GCNNs, many methods can be viewed as instances of a neural message passing motif; features of nodes are passed around their neighbors, aggregated and transformed to produce better nodes' representations. Nevertheless, these methods…",
      "authors": [
        "Tien Huu Do",
        "Duc Minh Nguyen",
        "Giannis Bekoulis",
        "Adrian Munteanu",
        "Nikos Deligiannis"
      ],
      "published": "2020-08-28T10:51:03Z",
      "updated": "2021-03-18T13:48:49Z",
      "primary_category": "cs.LG",
      "categories": [
        "cs.LG",
        "stat.ML"
      ],
      "comment": "Expert Systems with Applications, graph-based deep learning, graph neural networks, document classification",
      "journal_ref": "Expert Systems with Applications, 174 (2021), Elsevier",
      "doi": "10.1016/j.eswa.2021.114711",
      "doi_url": "https://doi.org/10.1016/j.eswa.2021.114711",
      "url": "https://arxiv.org/abs/2008.12578",
      "pdf_url": "https://arxiv.org/pdf/2008.12578v2"
    },
    {
      "arxiv_id": "2012.01380",
      "version": "v3",
      "title": "Deep Graph Neural Networks with Shallow Subgraph Samplers",
      "abstract": "While Graph Neural Networks (GNNs) are powerful models for learning representations on graphs, most state-of-the-art models do not have significant accuracy gain beyond two to three layers. Deep GNNs fundamentally need to address: 1). expressivity challenge due to oversmoothing, and 2). computation challenge due to neighborhood explosion. We propose a simple \"deep GNN, shallow sampler\" design…",
      "authors": [
        "Hanqing Zeng",
        "Muhan Zhang",
        "Yinglong Xia",
        "Ajitesh Srivastava",
        "Andrey Malevich"
      ],
      "published": "2020-12-02T18:23:48Z",
      "updated": "2022-03-23T05:52:16Z",
      "primary_category": "cs.LG",
      "categories": [
        "cs.LG"
      ],
      "comment": "The complete version of this paper is accepted to NeurIPS 2021, available on arXiv under the new title \"Decoupling the depth and scope of graph neural networks\" (arXiv:2201.07858). This version, \"Deep graph neural networks with shallow subgraph samplers\", is a short version and we withdraw it to avoid confusion. Please always refer to arXiv:2201.07858",
      "journal_ref": "",
      "doi": "",
      "doi_url": "",
      "url": "https://arxiv.org/abs/2012.01380",
      "pdf_url": "https://arxiv.org/pdf/2012.01380v3"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "arXiv Paper Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

## More

- Python SDK and examples for all DataGuru APIs: [github.com/dataguru-cc/dataguru-python](https://github.com/dataguru-cc/dataguru-python) ([docs](https://dataguru-python.readthedocs.io/))
- Every API, with a live playground: [https://dataguru.cc/apis/](https://dataguru.cc/apis/)
- Use DataGuru from Claude, ChatGPT or Cursor through the MCP server: [https://dataguru.cc/mcp/](https://dataguru.cc/mcp/)
- Run thousands of inputs from a CSV at half price with batch jobs: [https://dataguru.cc/documentation/](https://dataguru.cc/documentation/)
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Direct Macro](https://github.com/dataguru-cc/direct-macro-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [SHEIN](https://github.com/dataguru-cc/shein-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [State Bar of Texas](https://github.com/dataguru-cc/state-bar-of-texas-scraper-api), [Taobao](https://github.com/dataguru-cc/taobao-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [USPTO](https://github.com/dataguru-cc/uspto-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [WIPO](https://github.com/dataguru-cc/wipo-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [Yelp](https://github.com/dataguru-cc/yelp-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
