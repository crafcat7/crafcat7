#!/usr/bin/env python3
"""Refresh only the named README blocks using public GitHub REST data."""

from datetime import datetime, timedelta, timezone
from html import escape
import json
import os
from pathlib import Path
import re
from urllib.error import HTTPError
from urllib.parse import quote, urlencode, urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener


PROJECTS = (
    "crafcat7/ncnn-MoE-Runtime",
    "crafcat7/sukima",
    "crafcat7/Peakmon",
    "crafcat7/adaptive-replacement-cache",
)
UPSTREAM = ("Tencent/ncnn", "apache/nuttx", "symisc/unqlite")
README = Path(__file__).resolve().parents[1] / "README.md"
MAX_RESPONSE_BYTES = 8 * 1024 * 1024


class GitHubRedirectHandler(HTTPRedirectHandler):
    """Refuse a redirect that could send a GitHub token to another host."""

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        target = urlsplit(newurl)
        if target.scheme != "https" or target.netloc != "api.github.com":
            raise ValueError("Unexpected GitHub API redirect")
        return super().redirect_request(req, fp, code, msg, headers, newurl)


OPENER = build_opener(GitHubRedirectHandler())


def api(path, **params):
    """Read known public resources. Never put the token in a URL."""
    url = "https://api.github.com" + path
    if params:
        url += "?" + urlencode(params)
    headers = {
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "crafcat7-profile",
    }
    token = os.environ.get("GITHUB_TOKEN")
    # A repo-scoped Actions token may not authorize a cross-repo query.
    # All paths below refer to public repositories, so an anonymous read is
    # also valid. Do not turn an incomplete or failed response into an empty log.
    for credential in ([token, None] if token else [None]):
        request_headers = dict(headers)
        if credential:
            request_headers["Authorization"] = "Bearer " + credential
        try:
            with OPENER.open(Request(url, headers=request_headers), timeout=25) as response:
                data = response.read(MAX_RESPONSE_BYTES + 1)
            if len(data) > MAX_RESPONSE_BYTES:
                raise ValueError("GitHub response exceeded the size limit")
            return json.loads(data)
        except HTTPError as error:
            if credential and error.code in (401, 403, 404):
                continue
            raise


def safe_text(value, max_length=100):
    """External titles are display-only, never raw Markdown or HTML."""
    value = " ".join(str(value).split())
    if len(value) > max_length:
        value = value[:max_length - 1].rstrip() + "…"
    value = escape(value, quote=False)
    return re.sub(r"([\\\[\]\x60*_~|])", r"\\\1", value)


def timestamp(value):
    if not value:
        raise ValueError("Missing GitHub event timestamp")
    return datetime.fromisoformat(value.replace("Z", "+00:00")).astimezone(timezone.utc)


def line(when, label, url, detail=""):
    tail = " · " + safe_text(detail) if detail else ""
    return "- \x60" + when.strftime("%Y-%m-%d") + "\x60 [" + safe_text(label) + "](" + url + ")" + tail


def release_rows():
    results = []
    for repo in PROJECTS:
        releases = api("/repos/" + repo + "/releases", per_page=10)
        if not isinstance(releases, list):
            raise ValueError("Unexpected releases response")
        repo_results = []
        for release in releases:
            if release.get("draft") or not release.get("published_at"):
                continue
            tag = release["tag_name"]
            when = timestamp(release["published_at"])
            url = "https://github.com/" + repo + "/releases/tag/" + quote(tag, safe="")
            note = "pre-release" if release.get("prerelease") else "release"
            repo_results.append((when, repo, tag, url, note))
        if repo_results:
            results.append(max(repo_results, key=lambda row: (row[0], row[2])))
    results.sort(key=lambda row: (row[0], row[1], row[2]), reverse=True)
    return [
        line(when, repo.split("/", 1)[1] + " " + tag, url, note)
        for when, repo, tag, url, note in results[:4]
    ]


def commit_rows():
    results = []
    for repo in PROJECTS:
        commits = api("/repos/" + repo + "/commits", per_page=1)
        if not isinstance(commits, list) or not commits:
            raise ValueError("Missing default-branch commit for " + repo)
        item = commits[0]
        sha = item["sha"]
        if not re.fullmatch(r"[0-9a-f]{40}", sha):
            raise ValueError("Unexpected commit SHA")
        when = timestamp(item["commit"]["committer"]["date"])
        subject = item["commit"]["message"].splitlines()[0]
        url = "https://github.com/" + repo + "/commit/" + sha
        results.append((when, repo, sha, subject, url))
    results.sort(key=lambda row: (row[0], row[1]), reverse=True)
    return [
        line(when, repo.split("/", 1)[1] + " " + sha[:7], url, subject)
        for when, repo, sha, subject, url in results
    ]


def upstream_rows():
    cutoff = (datetime.now(timezone.utc) - timedelta(days=365)).date().isoformat()
    results = []
    for repo in UPSTREAM:
        query = f"repo:{repo} is:public is:pr is:merged author:crafcat7 merged:>={cutoff}"
        page = 1
        while True:
            result = api("/search/issues", q=query, sort="updated", order="desc",
                         per_page=100, page=page)
            if result.get("incomplete_results") or result.get("total_count", 0) > 1000:
                raise ValueError("Incomplete upstream search for " + repo)
            items = result["items"]
            for item in items:
                number = item["number"]
                if not isinstance(number, int) or number <= 0:
                    raise ValueError("Unexpected PR number")
                if item.get("user", {}).get("login", "").lower() != "crafcat7":
                    raise ValueError("Unexpected PR author")
                merge_date = item.get("pull_request", {}).get("merged_at")
                if not merge_date:
                    pr = api("/repos/" + repo + "/pulls/" + str(number))
                    merge_date = pr.get("merged_at")
                if not merge_date:
                    raise ValueError("PR search returned a non-merged item")
                when = timestamp(merge_date)
                url = "https://github.com/" + repo + "/pull/" + str(number)
                results.append((when, repo, number, item["title"], url))
            if page * 100 >= result["total_count"]:
                break
            if not items or page >= 10:
                raise ValueError("Upstream search returned incomplete pagination")
            page += 1
    results.sort(key=lambda row: (row[0], row[1], row[2]), reverse=True)
    return [
        line(when, repo + " #" + str(number), url, title)
        for when, repo, number, title, url in results[:6]
    ]


def replace_block(text, name, rows, empty):
    start = f"<!-- BEGIN: {name} -->"
    end = f"<!-- END: {name} -->"
    if text.count(start) != 1 or text.count(end) != 1:
        raise ValueError(f"Expected exactly one pair of markers for {name}")
    left, right = text.split(start)
    old, suffix = right.split(end)
    if "\n" not in old:
        raise ValueError(f"Malformed marker block for {name}")
    return left + start + "\n" + "\n".join(rows or [empty]) + "\n" + end + suffix


def refresh(document):
    # Gather every feed before modifying the document. If a request fails,
    # preserve the last good snapshot and fail the run.
    releases = release_rows()
    commits = commit_rows()
    upstream = upstream_rows()
    document = replace_block(document, "releases", releases, "_No published releases found._")
    document = replace_block(document, "commits", commits, "_No public project commits found._")
    return replace_block(document, "upstream", upstream, "_No merged upstream PRs in the last year._")


def main():
    old = README.read_text(encoding="utf-8")
    updated = refresh(old)
    if updated != old:
        README.write_text(updated, encoding="utf-8")
        print("Updated public activity blocks.")
    else:
        print("Public activity unchanged.")


if __name__ == "__main__":
    main()
