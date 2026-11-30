"""Collect and de-duplicate a user's Issue and PR search results through gh."""

import argparse
import json
import os
import subprocess
import sys
from datetime import date, datetime, time, timezone
from urllib.parse import urlsplit


def gh_json(*args):
    env = {**os.environ, "GH_PROMPT_DISABLED": "1"}
    # Select the caller's explicit repository or the current checkout.
    env.pop("GH_REPO", None)
    try:
        result = subprocess.run(
            ["gh", *args], capture_output=True, text=True, check=False,
            env=env,
        )
    except FileNotFoundError as error:
        raise RuntimeError("GitHub CLI（gh）が見つかりません。") from error
    if result.returncode:
        raise RuntimeError(result.stderr.strip() or f"gh exited {result.returncode}")
    try:
        return json.loads(result.stdout)
    except ValueError as error:
        raise RuntimeError("gh の出力を JSON として読み取れませんでした。") from error


def closed_filter(start, end):
    def utc_bound(day, local_time):
        value = datetime.combine(day, local_time).astimezone(timezone.utc)
        return value.isoformat(timespec="seconds").replace("+00:00", "Z")

    return f"is:closed closed:{utc_bound(start, time.min)}..{utc_bound(end, time.max)}"


def search(host, query, relation, candidates):
    """Keep confirmed pages even if a later page or another search fails."""
    problems = []
    seen = set()
    for page in range(1, 11):  # The search API exposes at most 1,000 results.
        try:
            result = gh_json(
                "api", "--hostname", host, "-X", "GET", "search/issues",
                "-f", f"q={query}", "-f", "sort=created", "-f", "order=asc",
                "-F", "per_page=100", "-F", f"page={page}",
            )
        except RuntimeError as error:
            problems.append(f"ページ {page} の取得失敗: {error}")
            break

        total = result["total_count"]
        if result["incomplete_results"] and "検索がタイムアウト" not in problems:
            problems.append("検索がタイムアウト")
        for item in result["items"]:
            url = item["html_url"]
            seen.add(url)
            if url not in candidates:
                candidates[url] = {
                    "kind": "PR" if "pull_request" in item else "Issue",
                    "number": item["number"], "title": item["title"], "url": url,
                    "state": item["state"], "matches": [],
                }
            if relation not in candidates[url]["matches"]:
                candidates[url]["matches"].append(relation)

        if page * 100 >= min(total, 1000) or len(result["items"]) < 100:
            if total > 1000:
                problems.append(f"検索上限1,000件（該当 {total} 件）")
            if len(seen) < min(total, 1000):
                problems.append(f"取得中に件数が変化（確認 {len(seen)} 件、検索結果 {total} 件）")
            break
    return [{"query": query, "reason": reason} for reason in problems]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", help="owner/repo or repository URL (default: current repository)")
    parser.add_argument("--team", action="store_true", help="include team review requests")
    parser.add_argument("--closed", nargs=2, metavar=("FROM", "THROUGH"), type=date.fromisoformat,
                        help="also include items closed within these local dates, inclusive")
    args = parser.parse_args()
    states = ["is:open"]
    if args.closed:
        if args.closed[0] > args.closed[1]:
            parser.error("--closed requires FROM <= THROUGH")
        states.append(closed_filter(*args.closed))

    target = ["--", args.repo] if args.repo else []
    try:
        repo = gh_json("repo", "view", "--json", "nameWithOwner,url", *target)
        host = urlsplit(repo["url"]).hostname
        viewer = gh_json("api", "--hostname", host, "user")["login"]
    except RuntimeError as error:
        print(error, file=sys.stderr)
        return 1

    name = repo["nameWithOwner"]
    filters = {
        "作成": f"author:{viewer}", "担当": f"assignee:{viewer}",
        "メンション": f"mentions:{viewer}", "コメント": f"commenter:{viewer}",
        "レビュー済み": f"is:pr reviewed-by:{viewer}",
        "個人宛てレビュー依頼": "is:pr user-review-requested:@me",
    }
    if args.team:
        filters["チーム宛てレビュー依頼"] = f"is:pr team-review-requested-user:{viewer}"

    candidates = {}
    problems = []
    for state in states:
        for relation, qualifier in filters.items():
            query = f"repo:{name} {state} {qualifier}"
            problems.extend(search(host, query, relation, candidates))

    report = {
        "repository": repo["url"], "viewer": viewer,
        "collected_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "scope": states, "team": args.team,
        "items": sorted(candidates.values(), key=lambda item: item["number"]),
        "problems": problems,
    }
    print(json.dumps(report, ensure_ascii=False))
    return 2 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
