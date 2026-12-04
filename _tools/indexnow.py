#!/usr/bin/env python3
"""IndexNow: tell Bing (and Yandex, Seznam, Naver) which URLs changed, so they recrawl quickly. Bing's index also feeds ChatGPT search.
Key file: /b4f713708998cceca7eb20d42fc232b1.txt at the site root (must stay published).
  python3 -I _tools/indexnow.py https://upversebible.com/page-a/ https://upversebible.com/page-b/
Prints the JSON body and a ready GET link. The cloud shell can't reach api.indexnow.org, so run it from a normal computer
or open the printed link in a browser (one URL per GET). Only ping URLs that really changed: don't resubmit the whole sitemap.
"""
import sys, json, urllib.parse, urllib.request
KEY = "b4f713708998cceca7eb20d42fc232b1"; HOST = "upversebible.com"
urls = [u for u in sys.argv[1:] if u.startswith(f"https://{HOST}/")]
body = {"host": HOST, "key": KEY, "keyLocation": f"https://{HOST}/{KEY}.txt", "urlList": urls}
print(json.dumps(body, indent=1))
for u in urls: print("GET:", "https://api.indexnow.org/indexnow?" + urllib.parse.urlencode({"url": u, "key": KEY}))
if urls and "--send" in sys.argv:
    req = urllib.request.Request("https://api.indexnow.org/indexnow", json.dumps(body).encode(), {"Content-Type": "application/json; charset=utf-8"})
    print(urllib.request.urlopen(req, timeout=20).status)
