# Newsletter and marketing push

- `../2027-01/`: the emails and pushes for one month. Copy the folder to start another.
- `reusable.json`: five starting points (new listings, festival, maker story, guide, contest). Text in
  [brackets] is for you to fill in.
- `template.html`: the design around every email.
- `listmonk-email-templates/`, `listmonk-static/`: the confirmation email and the social icons. They live in
  `/opt/listmonk/static` on the server, and must be copied back after a listmonk upgrade.
- Social links: `SOCIAL` in `newsletter.py`. WhatsApp goes through `shop.budeglobal.in/whatsapp`, whose target
  is in the shop's `src/lib/social.ts`.
- `excluded-listings.txt`: listings to leave out until their claims are checked.
- `newsletter.py`: builds, checks, loads, schedules and cancels. Run it without arguments for help.

## Each month

1. Write `emails.json` and `push.json`.
2. `python newsletter.py build 2027-02` and read the pages in `2027-02/preview/`.
3. `python newsletter.py check 2027-02` checks every listing, link, making time and length.
4. On the server: `load`, then `test 2027-02 <your address>`. The address must be a confirmed subscriber.
5. After approval: `schedule`. To stop it: `cancel`.

Pushes load through the backend: see `docs/features/BM-207-marketing-push.md` there.

## Rules

- Never invent a discount, deadline, review or stock claim. No prices: they go stale in an inbox.
- Say where physical items are delivered. Say "maker". Call a render a render.
- At most one email a week, because that is what people agreed to.
- On a festival day, send a greeting and sell nothing.
