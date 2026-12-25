#!/usr/bin/env python3
"""Build, check, load and schedule the Bude Made newsletter in listmonk. Standard library only.

    python newsletter.py build 2027-01            write preview pages to 2027-01/preview/
    python newsletter.py check 2027-01            check facts and links against the live shop
    python newsletter.py load 2027-01             create or update DRAFTS in listmonk
    python newsletter.py test 2027-01 you@...     send every draft to one existing subscriber; add keys to send only those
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
GET_IT_MADE = "/enquire"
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


HEAD = "font-family:Poppins,Arial,Helvetica,sans-serif;"
MARK = SHOP + "/bude-made-symbol.png"
FOOTER_PATHS = ("/", "/enquire", "/guides", "/makers")
ICONS = "https://newsletter.budeglobal.in/public/static/"  # Served by listmonk from listmonk-static/.
# (name, icon, address) of each official profile. Only accounts the owner has confirmed.
SOCIAL = (
    ("Instagram", "social-instagram.png", "https://www.instagram.com/bude_made_official/"),
    ("Facebook", "social-facebook.png", "https://www.facebook.com/profile.php?id=61596229075607"),
    ("WhatsApp community", "social-whatsapp.png", SHOP + "/whatsapp"),  # Redirects to the current invite link.
)


def section(inner: str, style: str = "background:#ffffff;padding:0 24px") -> str:
    return (
        '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">'
        f'<tr><td style="{style}">{inner}</td></tr></table>'
    )


def brand() -> str:
    """The mark with the name as real text, so it still shows when pictures are blocked."""
    return (
        '<table role="presentation" cellpadding="0" cellspacing="0" border="0"><tr>'
        f'<td valign="middle"><img src="{MARK}" width="38" height="35" alt="" style="display:block;border:0"></td>'
        f'<td valign="middle" style="{HEAD}padding-left:12px;font-size:18px;line-height:38px;font-weight:bold;'
        'letter-spacing:0.15em;color:#111827">BUDE MADE</td></tr></table>'
    )


def header(heading: str, intro: str, picture: str = "") -> str:
    inner = (
        f'<a href="{SHOP}/" style="text-decoration:none;color:#111827">{brand()}</a>'
        f'<h1 style="{HEAD}margin:30px 0 12px;font-size:36px;line-height:1.15;font-weight:bold;color:#111827">{html.escape(heading)}</h1>'
        f'<p style="margin:0;font-size:18px;line-height:1.5;color:#111827">{html.escape(intro)}</p>'
    )
    if picture:
        inner += f'<div style="padding-top:28px">{picture}</div>'
    return section(inner, f"background:#FFF8E7;border-top:5px solid #4169E1;padding:22px 24px {24 if picture else 32}px")


def social() -> str:
    """Icons with the name as alternative text, which mail apps show while pictures are blocked."""
    cells = "".join(
        f'<td style="padding:8px 24px 8px 0"><a href="{html.escape(url)}" title="{name}" '
        'style="color:#0066CC;font-size:14px;font-weight:bold;text-decoration:none">'
        f'<img src="{ICONS}{icon}" width="28" height="28" alt="{name}" style="display:block;border:0"></a></td>'
        for name, icon, url in SOCIAL
    )
    return f'<table role="presentation" cellpadding="0" cellspacing="0" border="0" style="margin:0 0 14px"><tr>{cells}</tr></table>'


def button(label: str, url: str, colour: str = "#0066CC") -> str:
    """Terracotta (#C2410C) is only for "Get it made" buttons: see brand/colors/palette.md."""
    return (
        '<table role="presentation" cellpadding="0" cellspacing="0" border="0" style="margin:0 0 16px"><tr>'
        f'<td bgcolor="{colour}" style="background:{colour};border-radius:8px"><a href="{html.escape(url)}@TrackLink" '
        f'style="{HEAD}display:inline-block;padding:14px 24px;color:#ffffff;font-size:16px;line-height:20px;'
        f'font-weight:bold;text-decoration:none">{html.escape(label)}</a></td></tr></table>'
    )


def words(text: str, style: str = "") -> str:
    return f'<p style="margin:0 0 16px;{style}">{html.escape(text)}</p>'


def picture_of(item: dict, listing: dict, url: str, lead: bool) -> str:
    photo = urllib.parse.quote(listing["images"][0]["url"], safe="")
    return (
        f'<a href="{html.escape(url)}@TrackLink"><img src="{SHOP}/_next/image?url={photo}&amp;w={1080 if lead else 384}&amp;q=75" '
        f'width="{552 if lead else 200}" alt="{html.escape(item["name"])}" '
        'style="width:100%;height:auto;display:block;border:0;border-radius:10px"></a>'
    )


def piece(item: dict, listing: dict, url: str, ready: str, lead: bool) -> str:
    """The first piece has its picture in the header and its own button. The rest are small rows."""
    esc, link = html.escape, html.escape(url) + "@TrackLink"
    about = (
        f'<h2 style="{HEAD}margin:0 0 4px;font-size:{24 if lead else 17}px;line-height:1.3">'
        f'<a href="{link}" style="color:#111827;text-decoration:none">{esc(item["name"])}</a></h2>'
        f'<p style="margin:0 0 6px;font-size:{16 if lead else 15}px;line-height:1.5">{esc(item["text"])}</p>'
        f'<p style="margin:0;color:#4b5563;font-size:13px;line-height:1.45">{esc(ready)}</p>'
    )
    if lead:
        return f'<div style="padding:12px 0 16px">{about}</div>' + button("View this piece", url) + '<div style="height:14px">&nbsp;</div>'
    return (
        '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin:0 0 20px"><tr>'
        f'<td width="38%" valign="top">{picture_of(item, listing, url, lead=False)}</td>'
        f'<td valign="top" style="padding-left:18px">{about}</td></tr></table>'
    )


def labelled(points: list) -> str:
    """"Label: explanation" lines as a two-column table."""
    rows = ""
    for point in points:
        label, _, rest = point.partition(": ")
        rest = rest[:1].upper() + rest[1:]
        rows += (
            f'<tr><td width="112" valign="top" style="{HEAD}padding:14px 14px 14px 0;border-top:1px solid #E2E8F0;'
            f'color:#C2410C;font-weight:bold;font-size:15px;line-height:1.5">{html.escape(label)}</td>'
            f'<td valign="top" style="padding:14px 0;border-top:1px solid #E2E8F0;font-size:15px;line-height:1.5">'
            f"{html.escape(rest)}</td></tr>"
        )
    return (
        '<table width="100%" role="presentation" cellpadding="0" cellspacing="0" border="0" '
        f'style="margin:0 0 20px;border-bottom:1px solid #E2E8F0">{rows}</table>'
    )


def bar_chart(chart: dict) -> str:
    rows = "".join(
        f'<p style="margin:0 0 4px;font-size:14px;line-height:1.4">{html.escape(label)}: <strong>{html.escape(value)}</strong></p>'
        '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin:0 0 14px"><tr>'
        f'<td width="{size}%" height="16" bgcolor="#4169E1" style="height:16px;font-size:1px;line-height:16px">&nbsp;</td>'
        + (f'<td height="16" bgcolor="#E2E8F0" style="height:16px;font-size:1px;line-height:16px">&nbsp;</td>' if size < 100 else "")
        + "</tr></table>"
        for label, value, size in chart["rows"]
    )
    title = f'<p style="{HEAD}margin:0 0 12px;font-weight:bold;font-size:16px;line-height:1.4">{html.escape(chart["title"])}</p>'
    return section(title + rows, "background:#F7F9FC;border-radius:10px;padding:18px 18px 6px") + '<div style="height:18px">&nbsp;</div>'


def render(email: dict, month: str, listings: dict) -> tuple[str, str]:
    """The HTML body for the listmonk template, and the plain-text version."""
    text = [email["heading"], ""]
    for line in email["intro"]:
        text.extend([line, ""])

    def link(path):
        return tracked(path, month, email["key"])

    items, picture = email.get("items", []), ""
    if items:
        picture = picture_of(items[0], listings[items[0]["slug"]], link("/p/" + items[0]["slug"]), lead=True)
    out = [
        # The filler keeps mail apps from adding the first words of the email to the preview line.
        f'<div style="display:none;max-height:0;overflow:hidden">{html.escape(email["preheader"])}{"&#847;&zwnj;&nbsp;" * 60}</div>',
        header(email["heading"], email["intro"][0], picture),
    ]
    more = [words(line) for line in email["intro"][1:]]
    main = [] if email.get("items") else more
    if email.get("points"):
        main.append(labelled(email["points"]))
        text.extend([*(f"- {point}" for point in email["points"]), ""])
    for place, line in enumerate(email.get("paragraphs", [])):
        main.append(words(line))
        text.extend([line, ""])
        if place == 0 and email.get("chart"):
            main.append(bar_chart(email["chart"]))
            text.extend([email["chart"]["title"], *(f"- {name}: {value}" for name, value, _ in email["chart"]["rows"]), ""])
    for place, item in enumerate(items):
        listing, url = listings[item["slug"]], link("/p/" + item["slug"])
        ready = f"Design render. Ready in about {int(listing['preparation_days'])} days, plus delivery."
        main.append(piece(item, listing, url, ready, lead=place == 0))
        text.extend([item["name"], item["text"], ready, url, ""])
    if email.get("items"):
        note = (
            f"These are physical items, printed after you order. The maker delivers only within {STATE}. "
            "Pictures are design renders, not photographs, and fine layer lines are normal on 3D prints."
        )
        main.extend(more)
        main.append(words(note, "font-size:14px;color:#4b5563;border-top:1px solid #E2E8F0;padding-top:16px;"))
        text.extend([note, ""])
    for cta in filter(None, (email["cta"], email.get("cta2"))):
        made = cta["path"].startswith("/get-it-made")
        main.append(button(cta["label"], link(cta["path"]), "#C2410C" if made else "#0066CC"))
        text.extend([f'{cta["label"]}: {link(cta["path"])}', ""])
    if email.get("closing"):
        main.append(words(email["closing"], "color:#4b5563;font-size:14px;"))
        text.extend([email["closing"], ""])
    out.append(section("\n".join(main), "background:#ffffff;padding:20px 24px 16px"))
    if email.get("items"):
        offer = "Describe what you want, and makers can reply with a quote. You choose which one to accept, if any."
        out.append(
            section(
                f'<h2 style="{HEAD}margin:0 0 6px;font-size:22px;line-height:1.3;color:#111827">Can\'t find it? Get it made.</h2>'
                + words(offer)
                + button("Get it made", link(GET_IT_MADE), "#C2410C"),
                "background:#FFF8E7;padding:26px 24px 12px",
            )
        )
        text.extend(["Can't find it? Get it made.", offer, link(GET_IT_MADE), ""])
    text.extend(
        [
            "Bude Made. Find it. Download it. Get it made.",
            "Bude Made, Coimbatore, Tamil Nadu 641015, India",
            "You get this because you signed up on shop.budeglobal.in and confirmed your address.",
            "Unsubscribe: {{ UnsubscribeURL }}",
        ]
    )
    return "\n".join(out), "\n".join(text)


def template() -> str:
    page = (HERE / "template.html").read_text(encoding="utf-8")
    return page.replace("[brand]", brand()).replace("[social]", social())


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
    paths.update(FOOTER_PATHS)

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
            paths.update(("/p/" + item["slug"], GET_IT_MADE))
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
            time.sleep(4)  # listmonk sends one a second and drops a test that waits in its queue.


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
        return send_test(month, listings, sys.argv[4:] or None, sys.argv[3])
    {"build": build, "check": check, "load": load, "schedule": schedule}[command](month, listings)


if __name__ == "__main__":
    main()
