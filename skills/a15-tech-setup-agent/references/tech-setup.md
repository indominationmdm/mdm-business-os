# Tech setup: the durable spine

Plan names, prices, inclusions and menus change (Hostinger renamed its plans in 2026): check them live on the provider's own pages before telling the owner, and write the date. Describe plans by what they do, then give today's name. This file holds what rarely changes.

## 1. Domain names

- From the brand name the customers already say. Short, easy to spell after hearing it on a call, no hyphens, no "0 or o" confusion.
- `.com` for a brand that may sell beyond India or already uses it; `.in` (or `.co.in`) is fine and trusted for an India-only business. Buy the other one too only if it is cheap and the owner wants protection.
- Check availability live; search the name quickly for another business using it in the same category (a clash is a risk, not legal advice).
- Registrant details: true details of the owner or the business, the owner's own real email and phone (the `.in` registry requires accurate details and rejects disposable emails). Privacy protection on where the extension allows it (not `.in` at Hostinger today; checked live). Auto-renew on, with a payment method the owner keeps valid.
- Free domain: a hosting plan often includes a domain free for the first year only; the renewal price is said before buying.
- A domain registered elsewhere: keep it there and point it; transfer only for a clear reason, and only the owner starts it (section 8 for the rules).

## 2. Choosing the hosting (Hostinger by default)

The agent chooses by need, checks today's plan names, inclusions and prices live (including renewal), and gives the reason in one line.

| The business needs | Usually enough | Why |
|---|---|---|
| A few landing pages built as a static site (A1) | A free static host (account made by the owner in their own name), or the smallest Hostinger plan if they also want email there | Static pages need no server |
| One to a few WordPress sites, normal traffic | Hostinger's entry multi-site shared plan | Several sites, free SSL, email for the first year |
| A business site that must not lose a day's work, or a small WooCommerce shop, or more traffic | The shared plan with daily backups and more resources | Daily backups |
| A busy shop or heavier sites | Hostinger Cloud, the smallest that fits | More resources, isolated |
| An agency running client sites | Hostinger's agency plans, or each client's own account with the agency invited (section 10) | Client ownership |
| Self-hosted tools: n8n, an automation server, a WhatsApp Cloud API webhook, apps | Hostinger VPS (KVM), smallest size that fits, only after section 5 | Full control, needs a maintainer |

Tenure: longer terms lower the monthly price but are paid upfront and renew at a higher price; show both and let the owner choose. Never call a plan "the best"; say why it fits.

## 3. Business email

- Options: the email included with the hosting (free for the first year on most plans, then a renewal price; show it), Google Workspace (Gmail look, calendar and Drive, per-user price), Zoho Mail (lower per-user price). Choose by how many people, whether they live in Gmail already, and price checked live, including renewal.
- Addresses: a general one (for example info@ or hello@) and named ones for people who write to customers.
- DNS records: **MX** (where mail goes), **SPF** (TXT, which servers may send for the domain; only one SPF record per domain, every sending tool's include merged into it, under 10 look-ups), **DKIM** (TXT or CNAME from each sending tool: the mailbox, the email marketing tool, the store, Razorpay mails if they send from the domain), **DMARC** (TXT at `_dmarc`, start with `p=none` and reports sent to a separate address or a free DMARC report service, not the owner's inbox; Claude summarises them at Q; tighten later). Gmail, Yahoo and Microsoft require authentication, and bulk senders need DMARC and one-click unsubscribe (checked live). Test by sending to and from a Gmail address and checking that SPF, DKIM and DMARC pass.
- **Moving from a Gmail address**: list where the old address is used (Google Business Profile, Meta, Razorpay, WhatsApp provider, invoices, visiting cards, the website) and update them one by one with the agents that own them (A11, A2, A16, A14, A1); keep the Gmail as a recovery address with forwarding; import old mail only if the owner wants.

## 4. Pointing a domain safely

1. Save every current DNS record (export or screenshot) into `dns-records.md`.
2. A day before, lower the TTL of the records that will change (where the panel allows).
3. If email already works on this domain, keep its MX, SPF, DKIM and DMARC records exactly; prefer changing only the website's A or CNAME records over changing nameservers. If nameservers must change: copy every record to the new DNS first; turn DNSSEC off at the old registrar before the move; after the move, delete the default MX and SPF records the new host may add and keep the existing email records.
4. One change at a time; changes can take minutes to hours to show.
5. SSL: switch on the free certificate, force https, choose www or non-www and redirect the other.
6. Test: the site on phone data and Wi-Fi, an email in and out, the SSL lock.
TXT records for other tools (Google Search Console, Meta domain verification, the email service) are added, never replacing an existing TXT record.

## 5. VPS safety checklist

**Before**: is the tool's managed cloud plan good enough (for n8n, n8n Cloud)? A VPS goes ahead only with a **named maintainer** (a staff member or a freelancer with team access) written in `tech-register.md`, who gives about 30 minutes a month. No maintainer: recommend the managed plan and say why. For n8n used for clients, check n8n's licence FAQ live (an agency may run workflows for clients when clients get results, not n8n logins); otherwise n8n Cloud or a licence.
**Who runs commands**: Claude never runs commands on a server, neither by SSH from this computer nor by typing in a browser terminal. The owner or the maintainer pastes one command at a time in hPanel's terminal and reads back the result (with no secrets in it). Prefer hPanel's buttons (SSH keys, firewall, snapshots, OS templates) over commands.
**Set-up order** (never change the order, or the owner can be locked out):
1. The provider's ready template (for example Ubuntu with n8n); the root password set in the panel by the owner and kept in their password manager.
2. An SSH key pair made on the owner's computer with a passphrase; only the public key (`.pub` text) is added in hPanel. Claude never opens, reads, prints or copies a private key file or the contents of the computer's `.ssh` folder.
3. Test login with the key in a **second** session while the first stays open.
4. Only then turn password login off.
5. Firewall in hPanel: allow 22, 80 and 443 first, then activate it. Check from outside that the tool's own port (n8n's 5678) is not open; Docker can publish ports past the server's own firewall.
6. Automatic security updates; a non-root user; the tool on a subdomain with SSL; the tool's login with two-factor where it has one.
7. Backups (section 11).
This sitting is split over two chats if the owner tires.
**Monthly** (by the maintainer): updates applied, disk space, backup exists, the tool's version, unknown logins.
Nothing that deletes data without a second yes and a fresh backup.

## 6. WordPress, ready for A1

One-click install from the hosting panel; the admin username not "admin"; the owner's email; time zone India; permalinks set; automatic backups on. The installer may add the host's own plugins, and two-factor login needs a plugin: list both in `tech-status.md` for A1 to decide at hand-off. Then A1 takes over.

## 7. The register

`tech-register.md`, one row per account: service, used for, account type ("owner's own" or "team's", as in `connections.md`, with the role in notes), renewal date, auto-renew on or off, two-factor on or off, backups, maintainer (for a VPS), notes. Never usernames, passwords, keys or recovery codes.

## 8. Moving accounts into the owner's name

When an agency, freelancer or ex-employee holds the domain, hosting or email, follow this ladder (Claude drafts each message; the owner sends it):
1. A polite written request with a date: change the registrant and account email to the owner's, or move the domain to the owner's account.
2. Meanwhile, to keep work moving: ask them to add only the records listed in `dns-records.md` (for example the new website's A record), so A1's launch does not wait.
3. Ask for the registrar's own options that need no transfer: team access, or an account-to-account move within the same registrar (checked live for that registrar).
4. A full transfer: the domain unlocked and the transfer (auth) code sent to the owner. Tell the owner first: a domain cannot move within 60 days of registration or a previous transfer (also for `.in`), a registrant change can start a 60-day lock at many registrars, the transfer usually adds a paid year, and **the DNS records do not move with the domain**: rebuild every record at the new place before switching nameservers.
5. Never buy a look-alike domain to get around the holder without first talking through the loss of search ranking and the brand.
Hosting: the owner opens their own account and the site is migrated (A1 or the provider's free migration, checked live), or the holder transfers the account. Until it is done, write it at the top of `tech-status.md` as a risk; do not change DNS in an account the owner does not control.

## 9. Known problems and fixes

- **Site down**: check the hosting's status page; whether the domain or hosting expired; whether DNS was changed recently (compare with `dns-records.md`); the error shown; then the hosting's support chat (the owner).
- **SSL error**: certificate expired or not issued after a DNS change; re-issue from the panel; force https only after it works.
- **Email not arriving or in spam**: MX wrong, two SPF records, DKIM missing, DMARC failing, the mailbox full; check each.
- **Domain about to expire or expired**: renew at once (the owner); grace and redemption periods differ by extension and redemption is costly (checked live for that extension); then turn on auto-renew.
- **Site hacked or redirecting**: do not delete anything; the owner changes hosting, WordPress and email passwords; restore the last clean backup; update everything; the hosting's security tools; then A1 checks the site.
- **Slow site**: with A1 (images, plugins, caching); a plan upgrade only when the numbers show the server is the limit.

## 10. Agencies and their clients' sites

Each client's domain stays in the client's own account. Hosting: the client's own Hostinger account with the agency invited through Hostinger's access sharing, or the agency's plan with a written hand-over route using the provider's ownership-transfer feature (checked live). One register row per client site: owner, renewal date, who pays, maintainer.

## 11. Backups that survive the host

Host backups stay at the host; keep one copy outside it. Monthly: a WordPress backup or export (the plugin or method A1 chooses) and, for n8n, the workflows exported without credentials, saved to the owner's Google Drive. Note where the n8n encryption key is kept (the owner's password manager), or saved credentials cannot be restored. Before A1 replaces an old site: a full backup of it and the list of its old page addresses for redirects.
