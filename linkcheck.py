#!/usr/bin/env python3
import sys, time, urllib.parse, urllib.request
from html.parser import HTMLParser

class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.out = set()
    def handle_starttag(self, tag, attrs):
        if tag == "a":
            for k, v in attrs:
                if k == "href" and v:
                    self.out.add(v)

def main(root, delay=0.5):
    seen, queue = set(), [root]
    while queue:
        url = queue.pop()
        if url in seen:
            continue
        seen.add(url)
        try:
            with urllib.request.urlopen(url, timeout=10) as r:
                code = r.status
                p = Links(); p.feed(r.read().decode("utf-8", "replace"))
                queue += [urllib.parse.urljoin(url, h) for h in p.out
                          if h.startswith(("/", "http"))]
        except urllib.error.HTTPError as e:
            code = e.code
        if code >= 400:
            print(code, url)
        time.sleep(delay)

if __name__ == "__main__":
    main(sys.argv[1])


