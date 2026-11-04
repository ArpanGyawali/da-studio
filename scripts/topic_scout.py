#!/usr/bin/env python
"""Topic scout: raw demand and coverage metrics for the topic backlog.

For every row in backlog/topics.csv (all statuses) plus optional extra seeds,
collect:
  - English Wikipedia pageviews (all-access, user agents) for the last 12 full
    months: monthly average, last month, peak month.
  - YouTube coverage: search.list for "<story> documentary" (and a second query
    "<flight> crash" for aviation rows), then videos.list + channels.list.
    The union of results is ranked by views; the top 5 are recorded with an
    outlier flag (views > 3x channel subscribers).

It never writes backlog/topics.csv: scoring (score/status/notes) stays a human
step. Output:
  data/cache/topic_scout/<slug>.json      per-row cache (re-used for 30 days)
  data/cache/topic_scout_YYYY-MM-DD.csv   one row per topic

Usage:
  python scripts/topic_scout.py [--extra-seeds seeds.csv] [--force] [--no-youtube]
                                [--max-searches 40]

Extra seeds use the same columns as backlog/topics.csv. Two optional columns
are honoured: yt_query (main query; "-" = skip YouTube for this row) and
yt_query2 (second query).
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import sys
import time
from pathlib import Path
from urllib.parse import quote

import pandas as pd
import requests
from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[1]
BACKLOG = ROOT / "backlog" / "topics.csv"
CACHE_DIR = ROOT / "data" / "cache" / "topic_scout"
OUT_DIR = ROOT / "data" / "cache"
CACHE_DAYS = 30
UA = {
    "User-Agent": "DecisionAltitudeTopicScout/1.0 "
    "(documentary topic research; low-volume batch script; https://www.mediawiki.org/wiki/API:Etiquette) "
    "python-requests"
}
YT = "https://www.googleapis.com/youtube/v3"

# Better YouTube queries for backlog rows whose Wikipedia title is not how
# people name the story. Everything else defaults to the Wikipedia title.
QUERY_OVERRIDES = {
    "everest-1996": ("1996 Everest disaster documentary", None),
    "lukla": ("Lukla airport documentary", "Lukla plane crash"),
    "death-zone": ("death zone Everest documentary", None),
    "deadliest-peak": ("Annapurna deadliest mountain documentary", None),
    "k2-2008": ("2008 K2 disaster documentary", None),
    "everest-2015-quake": ("2015 Everest base camp avalanche earthquake documentary", None),
    "khumbu-2014": ("2014 Everest avalanche Sherpa documentary", None),
    "annapurna-2014": ("2014 Annapurna blizzard Thorong La documentary", None),
    "mallory-irvine": ("Mallory and Irvine Everest documentary", None),
    "andes-1972": ("Andes plane crash 1972 survivors documentary", None),
    "endurance": ("Shackleton Endurance documentary", None),
    "erebus-901": ("Air New Zealand Flight 901 Erebus documentary", "Air New Zealand 901 crash"),
    "koepcke-1971": ("Juliane Koepcke documentary", None),
    "edmund-fitzgerald": ("Edmund Fitzgerald documentary", None),
    "gokyo-1995": ("Gokyo avalanche 1995 documentary", None),
}


# ----------------------------------------------------------------- Wikipedia
def wiki_get(url: str, **kw) -> requests.Response:
    """GET with polite back-off on 429/5xx (Wikimedia rate-limits bursts)."""
    for attempt in range(6):
        r = requests.get(url, headers=UA, timeout=30, **kw)
        if r.status_code not in (429, 500, 502, 503, 504):
            return r
        wait = float(r.headers.get("Retry-After") or 0) or 2 ** attempt * 2
        time.sleep(min(wait, 60))
    return r


def resolve_title(title: str) -> str | None:
    """Return the canonical article title (redirects followed), or None."""
    r = wiki_get(
        "https://en.wikipedia.org/w/api.php",
        params={"action": "query", "titles": title.replace("_", " "),
                "redirects": 1, "format": "json", "maxlag": 5},
    )
    r.raise_for_status()
    pages = r.json()["query"]["pages"]
    page = next(iter(pages.values()))
    if "missing" in page or "invalid" in page:
        return None
    return page["title"].replace(" ", "_")


def last_12_full_months(today: dt.date) -> tuple[str, str]:
    first_this = today.replace(day=1)
    end = first_this - dt.timedelta(days=1)                    # last day of last month
    start_year, start_month = end.year, end.month - 11
    if start_month <= 0:
        start_year, start_month = start_year - 1, start_month + 12
    return f"{start_year}{start_month:02d}01", end.strftime("%Y%m%d")


def pageviews(article: str, today: dt.date) -> dict:
    start, end = last_12_full_months(today)
    url = (
        "https://wikimedia.org/api/rest_v1/metrics/pageviews/per-article/"
        f"en.wikipedia/all-access/user/{quote(article, safe='')}/monthly/{start}/{end}"
    )
    r = wiki_get(url)
    r.raise_for_status()
    items = r.json().get("items", [])
    series = {it["timestamp"][:6]: it["views"] for it in items}
    if not series:
        return {"months": 0}
    last_key = end[:6]
    peak_key = max(series, key=series.get)
    return {
        "range": f"{start}-{end}",
        "months": len(series),
        # Months with no data count as 0 so a new article is not flattered.
        "monthly_avg": round(sum(series.values()) / 12),
        "last_month": series.get(last_key, 0),
        "peak_month": f"{peak_key[:4]}-{peak_key[4:]}",
        "peak_views": series[peak_key],
        "series": series,
    }


# ------------------------------------------------------------------ YouTube
class QuotaError(RuntimeError):
    pass


def yt_get(endpoint: str, key: str, **params) -> dict:
    r = requests.get(f"{YT}/{endpoint}", params={**params, "key": key}, timeout=30)
    if r.status_code == 403:
        reason = ""
        try:
            reason = r.json()["error"]["errors"][0]["reason"]
        except Exception:  # noqa: BLE001
            pass
        if "quota" in reason.lower() or "rateLimit" in reason:
            raise QuotaError(reason)
    if r.status_code >= 400:
        # Never echo the URL: it carries the key.
        raise RuntimeError(f"YouTube {endpoint} HTTP {r.status_code}: {r.text[:200]}")
    return r.json()


def yt_search(q: str, key: str) -> list[str]:
    data = yt_get("search", key, part="snippet", q=q, type="video",
                  maxResults=10, relevanceLanguage="en")
    return [it["id"]["videoId"] for it in data.get("items", [])]


def yt_details(video_ids: list[str], key: str, today: dt.date) -> list[dict]:
    if not video_ids:
        return []
    vids = yt_get("videos", key, part="snippet,statistics",
                  id=",".join(video_ids)).get("items", [])
    ch_ids = sorted({v["snippet"]["channelId"] for v in vids})
    subs = {}
    for i in range(0, len(ch_ids), 50):
        for c in yt_get("channels", key, part="statistics",
                        id=",".join(ch_ids[i:i + 50])).get("items", []):
            st = c.get("statistics", {})
            subs[c["id"]] = None if st.get("hiddenSubscriberCount") else int(st.get("subscriberCount", 0))
    out = []
    for v in vids:
        sn, st = v["snippet"], v.get("statistics", {})
        views = int(st.get("viewCount", 0))
        s = subs.get(sn["channelId"])
        pub = sn["publishedAt"][:10]
        age = (today - dt.date.fromisoformat(pub)).days / 365.25
        out.append({
            "id": v["id"], "title": sn["title"], "channel": sn["channelTitle"],
            "views": views, "published": pub, "age_years": round(age, 1),
            "channel_subs": s,
            "outlier": bool(s is not None and s > 0 and views > 3 * s),
        })
    return out


# --------------------------------------------------------------------- main
def default_queries(row: dict) -> tuple[str | None, str | None]:
    q1 = str(row.get("yt_query") or "").strip()
    q2 = str(row.get("yt_query2") or "").strip()
    if q1 == "-":
        return None, None
    if not q1 and row["slug"] in QUERY_OVERRIDES:
        return QUERY_OVERRIDES[row["slug"]]
    story = re.sub(r"\s*\(.*?\)", "", str(row["wikipedia_article"]).replace("_", " ")).strip()
    if not q1:
        q1 = f"{story} documentary"
    if not q2 and str(row.get("type")) == "aviation":
        q2 = f"{story} crash" if "crash" not in story.lower() else story
    return q1, (q2 or None)


def load_rows(extra: Path | None) -> list[dict]:
    df = pd.read_csv(BACKLOG, dtype=str, keep_default_na=False)
    df["source"] = "backlog"
    if extra:
        ex = pd.read_csv(extra, dtype=str, keep_default_na=False)
        missing = {"slug", "wikipedia_article"} - set(ex.columns)
        if missing:
            sys.exit(f"{extra}: missing columns {missing}")
        ex["source"] = "extra"
        ex = ex[~ex["slug"].isin(df["slug"])]
        df = pd.concat([df, ex], ignore_index=True).fillna("")
    return df.to_dict("records")


def scan_wikipedia(rec: dict, today: dt.date) -> None:
    rec["errors"] = [e for e in rec["errors"] if not e.startswith("wikipedia")]
    try:
        canon = resolve_title(rec["wikipedia_article"])
        rec["wikipedia_resolved"] = canon
        if canon is None:
            rec["errors"].append("wikipedia: article not found")
        else:
            rec["pageviews"] = pageviews(canon, today)
    except Exception as e:  # noqa: BLE001
        rec["errors"].append(f"wikipedia: {str(e)[:120]}")


def scan_row(row: dict, key: str | None, today: dt.date, budget: dict) -> dict:
    rec = {"slug": row["slug"], "title": row.get("title", ""), "region": row.get("region", ""),
           "type": row.get("type", ""), "status": row.get("status", ""), "source": row["source"],
           "wikipedia_article": row["wikipedia_article"], "scanned_at": today.isoformat(),
           "errors": []}
    scan_wikipedia(rec, today)

    q1, q2 = default_queries(row)
    rec["yt_query"], rec["yt_query2"] = q1, q2
    if key and q1 and not budget["quota_hit"]:
        ids: list[str] = []
        for q in [q for q in (q1, q2) if q]:
            if budget["used"] >= budget["max"]:
                rec["errors"].append(f"youtube: search budget reached, skipped '{q}'")
                continue
            try:
                budget["used"] += 1
                ids += [i for i in yt_search(q, key) if i not in ids]
            except QuotaError as e:
                budget["quota_hit"] = True
                rec["errors"].append(f"youtube quota: {e}")
                break
            except Exception as e:  # noqa: BLE001
                rec["errors"].append(f"youtube search: {e}")
        if ids:
            try:
                vids = yt_details(ids, key, today)
                rec["videos"] = sorted(vids, key=lambda v: v["views"], reverse=True)
            except QuotaError as e:
                budget["quota_hit"] = True
                rec["errors"].append(f"youtube quota: {e}")
            except Exception as e:  # noqa: BLE001
                rec["errors"].append(f"youtube details: {e}")
    elif q1 and budget["quota_hit"]:
        rec["errors"].append("youtube: skipped after quota error")
    return rec


def flatten(rec: dict) -> dict:
    pv = rec.get("pageviews", {})
    vids = rec.get("videos", [])
    top5 = vids[:5]
    row = {
        "slug": rec["slug"], "title": rec["title"], "region": rec["region"], "type": rec["type"],
        "status": rec["status"], "source": rec["source"],
        "wikipedia_article": rec["wikipedia_article"],
        "wikipedia_resolved": rec.get("wikipedia_resolved"),
        "pageviews_monthly_avg": pv.get("monthly_avg"),
        "pageviews_last_month": pv.get("last_month"),
        "pageviews_peak_month": pv.get("peak_month"),
        "pageviews_peak_views": pv.get("peak_views"),
        "pageviews_months": pv.get("months"),
        "yt_query": rec.get("yt_query"), "yt_query2": rec.get("yt_query2"),
        "yt_results": len(vids),
        "top_video_age_years": top5[0]["age_years"] if top5 else None,
        "top5_views_sum": sum(v["views"] for v in top5) if top5 else None,
        "top5_outliers": sum(v["outlier"] for v in top5) if top5 else None,
    }
    for i in range(5):
        v = top5[i] if i < len(top5) else {}
        for f in ("title", "channel", "views", "published", "channel_subs", "outlier", "id"):
            row[f"v{i+1}_{f}"] = v.get(f)
    row["scanned_at"] = rec["scanned_at"]
    row["errors"] = "; ".join(rec["errors"])
    return row


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--extra-seeds", type=Path)
    ap.add_argument("--force", action="store_true", help="ignore the 30-day cache")
    ap.add_argument("--no-youtube", action="store_true")
    ap.add_argument("--max-searches", type=int, default=40)
    args = ap.parse_args()

    load_dotenv(ROOT / ".env")
    key = None if args.no_youtube else os.environ.get("YOUTUBE_API_KEY")
    if not key and not args.no_youtube:
        print("YOUTUBE_API_KEY not set: Wikipedia only", file=sys.stderr)
    today = dt.date.today()
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    budget = {"used": 0, "max": args.max_searches, "quota_hit": False}

    out = []
    for row in load_rows(args.extra_seeds):
        cache = CACHE_DIR / f"{row['slug']}.json"
        rec = None
        if cache.exists() and not args.force:
            old = json.loads(cache.read_text())
            age = (today - dt.date.fromisoformat(old["scanned_at"])).days
            if age < CACHE_DAYS and old.get("wikipedia_article") == row["wikipedia_article"]:
                rec = old
                rec["source"], rec["status"] = row["source"], row.get("status", "")
                print(f"cached  {row['slug']} ({age} d old)")
                if any(e.startswith("wikipedia:") and "not found" not in e for e in rec["errors"]):
                    scan_wikipedia(rec, today)          # cheap: retry failed Wikipedia part only
                    cache.write_text(json.dumps(rec, indent=2, ensure_ascii=False))
                    print(f"  wikipedia refreshed: pv={rec.get('pageviews', {}).get('monthly_avg')}")
                    time.sleep(0.5)
        if rec is None:
            rec = scan_row(row, key, today, budget)
            cache.write_text(json.dumps(rec, indent=2, ensure_ascii=False))
            print(f"scanned {row['slug']}: pv={rec.get('pageviews', {}).get('monthly_avg')} "
                  f"videos={len(rec.get('videos', []))} errors={rec['errors'] or '-'}")
            time.sleep(0.2)
        out.append(flatten(rec))

    df = pd.DataFrame(out).sort_values("pageviews_monthly_avg", ascending=False, na_position="last")
    path = OUT_DIR / f"topic_scout_{today.isoformat()}.csv"
    df.to_csv(path, index=False)
    print(f"\n{len(df)} rows -> {path.relative_to(ROOT)}  (YouTube searches this run: {budget['used']}"
          f"{', QUOTA HIT' if budget['quota_hit'] else ''})")


if __name__ == "__main__":
    main()
