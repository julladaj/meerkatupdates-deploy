# Meerkat Updates — deploy runbook (TEMPORARY)

You are the OpenBot agent on this Linux server. This file is a one-time
instruction set from the team on the team Mac. Follow the steps below, then
report back.

## What is being deployed

meerkatupdates.com: a bilingual (Thai + English) AI / technology / game news
site, static Hugo build. The current package contains 20 The Hacker News
stories (38 Thai+English posts), a bento homepage (latest 5: one big tile +
four small) plus a 3-column grid, and the contact email
devilpooh@gmail.com on both contact pages.

## Steps

1. Clone the deploy repository (it contains the full Hugo source, the deploy
   scripts, and a prebuilt `public/`):

   ```bash
   git clone https://github.com/julladaj/meerkatupdates-deploy.git ~/meerkatupdates-site
   ```

   If `~/meerkatupdates-site` already exists from a previous deploy:
   `cd ~/meerkatupdates-site && git pull` instead.

2. `cd ~/meerkatupdates-site`

3. Deploy. The script is idempotent and safe to re-run; it installs nginx and
   Hugo if missing, builds the site, syncs `public/` to
   `/var/www/meerkatupdates`, and enables the nginx config:

   ```bash
   sudo DOMAIN=meerkatupdates.com ./deploy/deploy.sh --no-tls
   ```

   With HTTPS (only if DNS for `meerkatupdates.com` and
   `www.meerkatupdates.com` already points at this server, and you have a
   real email for certificates):

   ```bash
   sudo DOMAIN=meerkatupdates.com EMAIL=<real-email> ./deploy/deploy.sh --tls
   ```

4. Verify:
   - The site answers at `http://meerkatupdates.com/` (or `http://<server-ip>/`
     when DNS is not pointed here yet).
   - Home page shows a bento section with one big + four small tiles, and a
     3-column grid of the remaining stories below it.
   - `/contact/` (Thai) and `/en/contact/` show `devilpooh@gmail.com` as a
     clickable mailto link.
   - Thai and English article pages render; RSS feeds `/index.xml` and
     `/en/index.xml` load.
5. Report back: the final URL and what you did.

## Constraints

- Do not buy domains, change DNS, or spend money.
- Do not touch unrelated services or configurations.
- If the domain does not point at this server, serve on the server IP and
  report that URL instead.

## Cleanup

This runbook lives in the repository as the deploy documentation, so the
clone itself is kept (it is the source for future redeployments). If you
downloaded a temporary copy of this file anywhere, delete that copy.

## Future updates

`cd ~/meerkatupdates-site && git pull && sudo ./deploy/deploy.sh --no-tls`.
The team pushes new builds to the same repository; no other steps needed.