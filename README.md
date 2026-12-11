# arXiv Scraper API

Scrape arXiv with a JSON API. This repo has working Python examples for DataGuru's arXiv scraper APIs: arXiv Paper Details and arXiv Paper Search.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0012 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## arXiv APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [arXiv Paper Details](#arxiv-paper-details) | Get an arXiv paper's full record, including abstract, authors, subjects, submission and revision dates, version history, comments, journal reference, DOI, license and PDF, HTML and source links. | $0.0022 | [https://dataguru.cc/apis/arxiv-paper-details/](https://dataguru.cc/apis/arxiv-paper-details/) |
| [arXiv Paper Search](#arxiv-paper-search) | Search arXiv by keyword and get matching preprints with titles, authors, abstracts, categories, submission and update dates, journal references, DOIs and PDF links. | $0.0012 | [https://dataguru.cc/apis/arxiv-paper-search/](https://dataguru.cc/apis/arxiv-paper-search/) |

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
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Rate limit: 60 requests/minute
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
  "arxiv_id": "1234567890",
  "version": "string",
  "latest_version": "string",
  "title": "string",
  "abstract": "string",
  "authors": [
    {
      "name": "string",
      "affiliations": [
        "string"
      ]
    }
  ],
  "submitter": "string",
  "published": "string",
  "updated": "string",
  "primary_category": "string",
  "categories": [
    "string"
  ],
  "subjects": [
    {
      "name": "string",
      "code": "string"
    }
  ],
  "comment": "string",
  "journal_ref": "string",
  "report_number": "string",
  "msc_class": "string",
  "acm_class": "string",
  "doi": "string",
  "doi_url": "https://example.com/...",
  "arxiv_doi": "string",
  "license": "string",
  "versions": [
    {
      "version": "string",
      "date": "2026-01-01T12:00:00Z",
      "size": "string"
    }
  ],
  "url": "https://example.com/...",
  "pdf_url": "https://example.com/...",
  "html_url": "https://example.com/...",
  "source_url": "https://example.com/...",
  "error": "string",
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
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Rate limit: 60 requests/minute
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
  "query": "string",
  "search_query": "string",
  "category": "string",
  "sort": "relevance",
  "page": 0,
  "total_results": 0,
  "returned_results": 0,
  "results": [
    {
      "arxiv_id": "1234567890",
      "version": "string",
      "title": "string",
      "abstract": "string",
      "authors": [
        "string"
      ],
      "published": "string",
      "updated": "string",
      "primary_category": "string",
      "categories": [
        "string"
      ],
      "comment": "string",
      "journal_ref": "string",
      "doi": "string",
      "doi_url": "https://example.com/...",
      "url": "https://example.com/...",
      "pdf_url": "https://example.com/..."
    }
  ],
  "error": "string",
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
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
