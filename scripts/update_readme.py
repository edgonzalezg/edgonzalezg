"""Rewrites the latest-writing block of README.md from the site's RSS feed."""

import re
import urllib.request
import xml.etree.ElementTree as ET

FEED = "https://www.edggdev.cloud/en/rss.xml"
LIMIT = 5
START, END = "<!--WRITING:START-->", "<!--WRITING:END-->"


def latest() -> list[str]:
    request = urllib.request.Request(FEED, headers={"User-Agent": "profile-readme"})
    with urllib.request.urlopen(request, timeout=30) as response:
        root = ET.fromstring(response.read())
    return [f"- [{item.findtext('title')}]({item.findtext('link')})" for item in root.iter("item")][:LIMIT]


def main() -> None:
    with open("README.md", encoding="utf-8") as f:
        readme = f.read()
    block = "\n".join([START, *latest(), END])
    updated = re.sub(re.escape(START) + r".*?" + re.escape(END), block, readme, flags=re.S)
    with open("README.md", "w", encoding="utf-8") as f:
        f.write(updated)


if __name__ == "__main__":
    main()
