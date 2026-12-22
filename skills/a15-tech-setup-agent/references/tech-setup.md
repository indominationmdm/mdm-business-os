# Tech setup: the durable spine

Plan names, prices, inclusions and menus change: check them live on the provider's own pages before telling the owner, and write the date. This file holds what rarely changes.

## 1. Domain names

- From the brand name the customers already say. Short, easy to spell after hearing it on a call, no hyphens, no "0 or o" confusion.
- `.com` for a brand that may sell beyond India or already uses it; `.in` (or `.co.in`) is fine and trusted for an India-only business. Buy the other one too only if it is cheap and the owner wants protection.
- Check availability live; search the name quickly for another business using it in the same category (a clash is a risk, not legal advice).
- Registrant details: the owner or the business, the owner's own email and phone. Privacy protection on. Auto-renew on, with a payment method the owner keeps valid.
- A domain registered elsewhere: keep it there and point it; transfer only if there is a clear reason (everything in one place, the old registrar is unreliable), and only the owner starts it.

## 2. Choosing the hosting (Hostinger by default)

The agent chooses by need, checks the current plan names and prices live (including renewal), and gives the reason in one line.

| The business needs | Usually enough | Why |
|---|---|---|
| A few landing pages built as a static site (A1) | A free static host, or the smallest Hostinger plan if they also want email there | Static pages need no server |
| One to a few WordPress sites, normal traffic | Hostinger's mid shared plan (Premium today) | Several sites, email, free SSL; weekly backups |
| A business site that must not lose a day's work, or a small WooCommerce shop, or more traffic | Hostinger's higher shared plan (Business today) | Daily backups and more resources |
| A busy shop, many sites, an agency's clients | Hostinger Cloud (Cloud Startup today) | More resources, isolated |
| Self-hosted tools: n8n, an automation server, a WhatsApp Cloud API webhook, apps | Hostinger VPS (KVM), smallest size that fits, after section 5 | Full control, needs upkeep |

Tenure: longer terms lower the monthly price but are paid upfront and renew at a higher price; show both and let the owner choose. Never call a plan "the best"; say why it fits.

## 3. Business email

- Options: the email included with the hosting (cheapest, fine for a few addresses), Google Workspace (Gmail look, calendar and Drive, per-user price), Zoho Mail (lower per-user price). Choose by how many people, whether they live in Gmail already, and price checked live.
- Addresses: a general one (for example info@ or hello@) and named ones for people who write to customers.
- DNS records: **MX** (where mail goes), **SPF** (TXT, which servers may send for the domain; only one SPF record per domain, merge senders into it), **DKIM** (TXT or CNAME from the email service), **DMARC** (TXT at `_dmarc`, start with `p=none` and a report address, tighten later). Test by sending to and from a Gmail address and checking that SPF, DKIM and DMARC pass.

## 4. Pointing a domain safely

1. Save every current DNS record (export or screenshot) into `dns-records.md`.
2. If email already works on this domain, keep its MX, SPF, DKIM and DMARC records exactly; prefer changing only the website's A or CNAME records over changing nameservers. If nameservers must change, copy the email records to the new DNS first.
3. One change at a time; changes can take minutes to hours to show.
4. SSL: switch on the free certificate, force https, choose www or non-www and redirect the other.
5. Test: the site on phone data and Wi-Fi, an email in and out, the SSL lock.
TXT records for other tools (Google Search Console, Meta domain verification, the email service) are added, never replacing an existing TXT record.

## 5. VPS safety checklist

Before: is a managed version of the tool good enough (its own cloud plan)? Who will look after the server every month? If nobody, do not buy a VPS.
Set-up: the provider's ready template where one exists (for example Ubuntu with n8n); a strong root setup done through the panel by the owner; login by SSH key (generated on the owner's computer; the private key never leaves it); password login off; the firewall allowing only needed ports (SSH, 80, 443); automatic security updates; a non-root user; the tool on a subdomain with SSL; backups or snapshots scheduled; the tool's own login with two-factor where it has it.
Monthly: updates applied, disk space, backup exists, the tool's version, unknown logins.
Commands: shown and explained first, run only on the owner's yes for each; nothing that deletes data without a second yes and a backup.

## 6. WordPress, ready for A1

One-click install from the hosting panel; the admin username not "admin"; the owner's email; two-factor login; time zone India; permalinks set; automatic backups on; no extra plugins (A1 chooses). Then A1 takes over.

## 7. The register

`tech-register.md`, one row per account: service, used for, account type ("owner's own" or "team access for <role>"), renewal date, auto-renew on or off, two-factor on or off, backups, notes. Never usernames, passwords, keys or recovery codes.

## 8. Moving accounts into the owner's name

When an agency, freelancer or ex-employee holds the domain, hosting or email:
- The owner asks them, in writing, to either change the registrant and account email to the owner's, or unlock the domain and send the transfer (auth) code so the owner can transfer it into their own account.
- Hosting: the owner opens their own account and the site is migrated (A1 or the provider's free migration, checked live), or the holder transfers the account.
- Until then, write it at the top of `tech-status.md` as a risk; do not change DNS in an account the owner does not control.

## 9. Known problems and fixes

- **Site down**: check the hosting's status page; whether the domain or hosting expired; whether DNS was changed recently (compare with `dns-records.md`); the error shown; then the hosting's support chat (the owner).
- **SSL error**: certificate expired or not issued after a DNS change; re-issue from the panel; force https only after it works.
- **Email not arriving or in spam**: MX wrong, two SPF records, DKIM missing, DMARC failing, the mailbox full; check each.
- **Domain about to expire or expired**: renew at once (the owner); most registrars allow a grace period, checked live; then turn on auto-renew.
- **Site hacked or redirecting**: do not delete anything; the owner changes hosting, WordPress and email passwords; restore the last clean backup; update everything; the hosting's security tools; then A1 checks the site.
- **Slow site**: with A1 (images, plugins, caching); a plan upgrade only when the numbers show the server is the limit.
