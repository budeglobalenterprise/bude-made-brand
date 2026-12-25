#!/usr/bin/env python3
"""Build, check, load and schedule the Bude Made newsletter in listmonk. Standard library only.

    python newsletter.py build 2027-01            write preview pages to 2027-01/preview/
    python newsletter.py check 2027-01            check facts and links against the live shop
    python newsletter.py load 2027-01             create or update DRAFTS in listmonk
    python newsletter.py test 2027-01 you@...     send every draft to one existing subscriber
    python newsletter.py schedule 2027-01         after approval: check again, then schedule
    python newsletter.py cancel 2027-01           put scheduled emails back to draft
    python newsletter.py welcome 2027-01          email new confirmed subscribers once (run hourly)

The last five talk to listmonk, so run them on the server. The API user and token are read from
LISTMONK_TOKEN_FILE (default ~/.config/bude-made/listmonk-api), one line: user:token
"""

from __future__ import annotations

import html
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
SHOP = "https://shop.budeglobal.in"
API = SHOP + "/api/method/bude_made_marketplace.api.v1."
LISTMONK = os.environ.get("LISTMONK_URL", "http://127.0.0.1:9010")
TOKEN_FILE = Path(os.environ.get("LISTMONK_TOKEN_FILE", "~/.config/bude-made/listmonk-api")).expanduser()
LIST_NAME = "Bude Made newsletter"
STATE = "Tamil Nadu"
IST = timezone(timedelta(hours=5, minutes=30))
# Listings moved from the demo makers. Their material and size claims are not checked by the owner yet.
EXCLUDED = set((HERE / "excluded-listings.txt").read_text(encoding="utf-8").split())


def fetch(url: str, data=None, method=None, headers=None):
    body = None if data is None else json.dumps(data).encode()
    request = urllib.request.Request(url, body, {"Content-Type": "application/json", "User-Agent": "newsletter-script/1.0", **(headers or {})}, method=method)
    with urllib.request.urlopen(request, timeout=30) as response:
        return response.read()


def listmonk(path: str, data=None, method=None):
    token = TOKEN_FILE.read_text(encoding="utf-8").strip()
    try:
        answer = json.loads(fetch(LISTMONK + "/api/" + path, data, method, {"Authorization": f"token {token}"}))
    except urllib.error.HTTPError as error:
        sys.exit(f"listmonk refused {path}: {error.code} {error.read().decode()[:300]}")
    return answer["data"]


def read(month: str, name: str) -> list[dict]:
    return json.loads((HERE.parent / month / name).read_text(encoding="utf-8"))


def live_listings() -> dict[str, dict]:
    found, offset = {}, 0
    while True:
        page = json.loads(fetch(f"{API}product.list_published_products?limit=100&offset={offset}"))["data"]
        found.update({item["slug"]: item for item in page["results"]})
        offset += len(page["results"])
        if not page["has_more"] or not page["results"]:
            return found


def tracked(path: str, month: str, key: str) -> str:
    """A shop address with UTM tags for GA4. listmonk counts clicks in total, never per person."""
    return f"{SHOP}{path}?utm_source=newsletter&utm_medium=email&utm_campaign={month}-{key}"


def render(email: dict, month: str, listings: dict) -> tuple[str, str]:
    """The HTML body for the listmonk template, and the plain-text version."""
    esc = html.escape
    out, text = [], [email["heading"], ""]

    def paragraph(words, style=""):
        out.append(f'<p style="margin:0 0 16px;{style}">{esc(words)}</p>')
        text.extend([words, ""])

    def link(path):
        return tracked(path, month, email["key"])

    def button(cta, filled=True):
        look = "background:#4169E1;color:#ffffff;" if filled else "background:#ffffff;color:#0066CC;"
        out.append(
            f'<p style="margin:0 0 14px"><a href="{esc(link(cta["path"]))}@TrackLink" style="{look}'
            "display:inline-block;padding:13px 24px;border:2px solid #4169E1;border-radius:8px;"
            f'font-weight:bold;text-decoration:none">{esc(cta["label"])}</a></p>'
        )
        text.extend([f'{cta["label"]}: {link(cta["path"])}', ""])

    out.append(f'<div style="display:none;max-height:0;overflow:hidden">{esc(email["preheader"])}</div>')
    for words in email["intro"]:
        paragraph(words)
    if email.get("points"):
        out.append('<ul style="margin:0 0 16px;padding-left:20px">')
        for words in email["points"]:
            out.append(f'<li style="margin:0 0 8px">{esc(words)}</li>')
            text.append(f"- {words}")
        out.append("</ul>")
        text.append("")
    for words in email.get("paragraphs", []):
        paragraph(words)
    for item in email.get("items", []):
        listing, url = listings[item["slug"]], link("/p/" + item["slug"])
        photo = urllib.parse.quote(listing["images"][0]["url"], safe="")
        days = int(listing["preparation_days"])
        ready = f"Design render. Ready in about {days} days, plus delivery."
        out.append(
            '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="margin:0 0 24px">'
            f'<tr><td><a href="{esc(url)}@TrackLink"><img src="{SHOP}/_next/image?url={photo}&amp;w=640&amp;q=75" '
            f'width="536" alt="{esc(item["name"])}" style="width:100%;height:auto;display:block;border-radius:10px"></a></td></tr>'
            f'<tr><td style="padding-top:12px"><a href="{esc(url)}@TrackLink" style="font-size:18px;font-weight:bold;'
            f'color:#0066CC;text-decoration:none">{esc(item["name"])}</a>'
            f'<p style="margin:4px 0 0">{esc(item["text"])}</p>'
            f'<p style="margin:4px 0 0;color:#4b5563;font-size:14px">{ready}</p></td></tr></table>'
        )
        text.extend([item["name"], item["text"], ready, url, ""])
    if email.get("items"):
        paragraph(
            f"These are physical items, printed after you order. The maker delivers only within {STATE}. "
            "Pictures are design renders, not photographs, and fine layer lines are normal on 3D prints.",
            "background:#FFF8E7;color:#111827;padding:14px 16px;border-radius:8px;font-size:14px;",
        )
    button(email["cta"])
    if email.get("cta2"):
        button(email["cta2"], filled=False)
    if email.get("closing"):
        paragraph(email["closing"], "color:#4b5563;font-size:14px;")
    text.extend(
        [
            "Bude Made. Find it. Download it. Get it made.",
            "You get this because you signed up on shop.budeglobal.in and confirmed your address.",
            "Unsubscribe: {{ UnsubscribeURL }}",
        ]
    )
    return "\n".join(out), "\n".join(text)


def template() -> str:
    return (HERE / "template.html").read_text(encoding="utf-8")


def full_page(email: dict, body: str) -> str:
    """What a reader sees, for previews. listmonk fills the same places itself when it sends."""
    page = template().replace('{{ template "content" . }}', body).replace("{{ TrackView }}", "")
    page = page.replace("{{ .Campaign.Subject }}", html.escape(email["heading"])).replace("@TrackLink", "")
    return re.sub(r"\{\{ \w+URL \}\}", "#", page)


def build(month: str, listings: dict) -> None:
    folder = HERE.parent / month / "preview"
    folder.mkdir(exist_ok=True)
    for email in read(month, "emails.json"):
        body, text = render(email, month, listings)
        (folder / f"{email['key']}.html").write_text(full_page(email, body), encoding="utf-8", newline="\n")
        (folder / f"{email['key']}.txt").write_text(text, encoding="utf-8", newline="\n")
        print("built", email["key"], len(body), "bytes")


def check(month: str, listings: dict) -> None:
    problems, paths = [], set()
    emails, pushes = read(month, "emails.json"), read(month, "push.json")

    def physical(slug, where):
        listing = listings.get(slug)
        if slug in EXCLUDED:
            problems.append(f"{where}: {slug} is on the excluded list")
        if not listing:
            problems.append(f"{where}: {slug} is not published")
        elif not listing["seller_accepting_orders"] or listing["seller_is_demo"]:
            problems.append(f"{where}: {slug} cannot be ordered")

    def tag(path, where):
        slug = path.removeprefix("/tag/")
        shown = [s for s, item in listings.items() if slug in {t["slug"] for t in item["tags"]}]
        if not shown or EXCLUDED & set(shown):
            problems.append(f"{where}: {path} is empty or shows an excluded listing")

    for email in emails:
        where = f"email {email['key']}"
        _body, text = render(email, month, listings)
        if len(email["subject"]) > 60:
            problems.append(f"{where}: subject is longer than 60 characters")
        for item in email.get("items", []):
            physical(item["slug"], where)
            paths.add("/p/" + item["slug"])
        for cta in filter(None, (email["cta"], email.get("cta2"))):
            paths.add(cta["path"])
            if cta["path"].startswith("/tag/"):
                tag(cta["path"], where)
        wording(text, where, problems)
    if len({p["send_on"][:10] for p in pushes}) != len(pushes):
        problems.append("two pushes share a day")
    for push in pushes:
        where, path = f"push {push['send_on'][:10]}", push["link"].split("?")[0]
        paths.add(path)
        wording(push["title"] + " " + push["body"], where, problems)
        if len(push["title"]) > 45 or len(push["body"]) > 110:
            problems.append(f"{where}: too long ({len(push['title'])} and {len(push['body'])})")
        if path.startswith("/p/"):
            physical(path[3:], where)
        elif path.startswith("/tag/"):
            tag(path, where)
        if path.startswith(("/p/", "/tag/")) and f"{STATE} only." not in push["body"]:
            problems.append(f"{where}: does not say where it is delivered")
        days = re.search(r"[Aa]bout (\d+) days to make", push["body"])
        if days and int(days[1]) != int(listings[path[3:]]["preparation_days"]):
            problems.append(f"{where}: the listing says {listings[path[3:]]['preparation_days']} days")
        wants_friday = push["cadence"] == "Weekly"
        if wants_friday != (datetime.fromisoformat(push["send_on"]).weekday() == 4):
            problems.append(f"{where}: Weekly items go out on Fridays, and only they do")

    def opens(path):
        started = time.monotonic()
        try:
            fetch(SHOP + path)
        except (urllib.error.URLError, TimeoutError) as error:
            return f"{path} does not open: {error}"
        finally:
            time.sleep(1)  # The shop fails under many uncached product pages a minute.
        if time.monotonic() - started > 9:
            print(f"slow, {time.monotonic() - started - 1:.0f}s: {path}")

    with ThreadPoolExecutor(3) as pool:
        problems.extend(filter(None, pool.map(opens, sorted(paths))))
    print(f"{len(emails)} emails, {len(pushes)} pushes, {len(paths)} pages checked")
    if problems:
        sys.exit("\n".join(["Problems:", *problems]))
    print("No problems found")


def wording(text: str, where: str, problems: list) -> None:
    for bad in ("\u2014", "\u2013", "₹", " Rs", "% off", "hurry", "limited time", "last chance", "vendor", "photo of"):
        if bad.lower() in text.lower():
            problems.append(f"{where}: contains {bad!r}")


def template_id() -> int:
    name, body = "Bude Made newsletter", template()
    known = next((t for t in listmonk("templates") if t["name"] == name), None)
    data = {"name": name, "type": "campaign", "body": body}
    if known:
        listmonk(f"templates/{known['id']}", data, "PUT")
        return known["id"]
    return listmonk("templates", data, "POST")["id"]


def campaigns(month: str) -> dict[str, dict]:
    found = listmonk("campaigns?per_page=all&no_body=true")["results"]
    return {c["name"].split(": ", 1)[1]: c for c in found if c["name"].startswith(month + ": ")}


def payload(email: dict, month: str, listings: dict, template: int, list_id: int) -> dict:
    body, text = render(email, month, listings)
    return {
        "name": f"{month}: {email['key']}",
        "subject": email["subject"],
        "lists": [list_id],
        "type": "regular",
        "content_type": "html",
        "messenger": "email",
        "body": body,
        "altbody": text,
        "template_id": template,
        "tags": ["bude-made", month],
    }


def newsletter_list() -> int:
    found = listmonk("lists?per_page=all")["results"]
    match = [entry for entry in found if entry["name"] == LIST_NAME]
    if len(match) != 1 or match[0]["optin"] != "double":
        sys.exit(f"Expected one double opt-in list called {LIST_NAME!r}")
    return match[0]["id"]


def load(month: str, listings: dict) -> None:
    template, list_id, known = template_id(), newsletter_list(), campaigns(month)
    for email in read(month, "emails.json"):
        data, old = payload(email, month, listings, template, list_id), known.get(email["key"])
        if old and old["status"] != "draft":
            print("left alone, already", old["status"], email["key"])
            continue
        listmonk(f"campaigns/{old['id']}" if old else "campaigns", data, "PUT" if old else "POST")
        print("draft saved", email["key"])


def send_test(month: str, listings: dict, keys, address: str) -> None:
    """listmonk's test send. It is a real email with working unsubscribe links, to one subscriber."""
    template, list_id, known = template_id(), newsletter_list(), campaigns(month)
    for email in read(month, "emails.json"):
        if keys is None or email["key"] in keys:
            data = payload(email, month, listings, template, list_id) | {"subscribers": [address]}
            listmonk(f"campaigns/{known[email['key']]['id']}/test", data, "POST")


def schedule(month: str, listings: dict) -> None:
    check(month, listings)
    load(month, listings)
    template, list_id, known = template_id(), newsletter_list(), campaigns(month)
    for email in read(month, "emails.json"):
        if "send_on" not in email or known[email["key"]]["status"] != "draft":
            continue
        when = datetime.fromisoformat(email["send_on"]).replace(tzinfo=IST)
        if when <= datetime.now(IST):
            print("dropped, its time has passed:", email["key"])
            continue
        path = f"campaigns/{known[email['key']]['id']}"
        listmonk(path, payload(email, month, listings, template, list_id) | {"send_at": when.isoformat()}, "PUT")
        listmonk(path + "/status", {"status": "scheduled"}, "PUT")
        print("scheduled", email["key"], when.isoformat())


def cancel(month: str) -> None:
    for key, campaign in campaigns(month).items():
        if campaign["status"] == "scheduled":
            listmonk(f"campaigns/{campaign['id']}/status", {"status": "draft"}, "PUT")
            print("back to draft", key)


def welcome(month: str, listings: dict) -> None:
    """Greet each newly confirmed subscriber once. listmonk has no welcome email of its own.

    The address is written down before the email goes out: a crash can lose a welcome, never repeat it.
    """
    done_file = TOKEN_FILE.parent / "newsletter-welcomed"
    done = set(done_file.read_text(encoding="utf-8").split()) if done_file.exists() else set()
    # ponytail: reads the whole list each hour; ask for recent people only when it reaches thousands.
    people = listmonk(f"subscribers?list_id={newsletter_list()}&subscription_status=confirmed&per_page=all")["results"]
    for person in people:
        if person["status"] == "enabled" and person["uuid"] not in done:
            with done_file.open("a", encoding="utf-8") as out:
                out.write(person["uuid"] + "\n")
            send_test(month, listings, {"welcome"}, person["email"])
            print("welcomed one subscriber")


def main() -> None:
    if len(sys.argv) < 3 or not re.fullmatch(r"\d{4}-\d{2}", sys.argv[2]):
        sys.exit(__doc__)
    command, month = sys.argv[1:3]
    if command == "cancel":
        return cancel(month)
    if command == "welcome":
        return welcome(month, {})
    listings = live_listings()
    if command == "test":
        return send_test(month, listings, None, sys.argv[3])
    {"build": build, "check": check, "load": load, "schedule": schedule}[command](month, listings)


if __name__ == "__main__":
    main()
