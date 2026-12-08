# news-ai-access-study

Data behind the results that the paper "What Claude will not fetch" takes from the news-ai-access project: two runs of the `domain_info` endpoint on news sites, and how those sites answered a research bot. The paper, its main run and its other data are in [claude-api-domain-info-study](https://gitlab.com/bart-turczynski/claude-api-domain-info-study).

## Reproduce

Python 3.9 or later, no packages:

```
shasum -a 256 -c SHA256SUMS
python3 -I reproduce.py --check
```

`reproduce.py` recomputes the share of news domains that refused the bot, on the blocklist and not on it. Two scripts in claude-api-domain-info-study read this repository for the rest: `scripts/snapshot_stability.py` compares the runs, and `study/probe-20261113/news_roots.py` counts refusals by country and subdomain-only listings.

## Replicate

The endpoint runs were made with the same method as the main run; its code is `R/domaininfo.R` in claude-api-domain-info-study. Fresh answers are a replication, not a reproduction: the blocklist and the web change, so results may differ.

## Data

| Path | What it holds |
|---|---|
| `data/raw/domaininfo-2026-11-10/` | Answers for the domains and hostnames of news publishers, asked 2026-11-10/11 |
| `data/raw/domaininfo-steinacker-2026-11-25/` | Answers for a published list of news sites, asked 2026-11-25 |
| `data/derived/frame.csv` | The publisher country that Media Cloud gives for each news domain |
| `data/derived/bot-answers.csv` | How each news domain answered a self-identified research bot at its homepage: `enforced` (refused or challenged), `open`, `rate_limited`, `mixed` or `indeterminate` |

In each run, `answers.tsv` holds one row per request, `names.tsv` the names asked and `run.dcf` the settings. The pages that the bot was served are not published.

## Licenses

Code: MIT (`LICENSE`). Data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), except third-party values, which keep their sources' terms: the news domains and countries come from [Media Cloud](https://www.mediacloud.org).
