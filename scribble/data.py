import json
import os
from datetime import datetime, timedelta
from urllib.request import Request, urlopen
from zoneinfo import ZoneInfo

QUERY = "query($login:String!){user(login:$login){contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}}}}}"


def today():
    return datetime.now(ZoneInfo("Europe/Bratislava")).date()


def contributions(login, day, span=28):
    body = json.dumps({"query": QUERY, "variables": {"login": login}}).encode()
    headers = {"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}", "User-Agent": "scribble"}
    with urlopen(Request("https://api.github.com/graphql", body, headers), timeout=30) as response:
        calendar = json.load(response)["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    days = {d["date"]: d["contributionCount"] for week in calendar["weeks"] for d in week["contributionDays"]}
    counts = [days.get(str(day - timedelta(days=span - 1 - i)), 0) for i in range(span)]
    return counts, calendar["totalContributions"]
