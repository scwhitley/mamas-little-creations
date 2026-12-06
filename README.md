# Mama's Little Creations · website concepts

Pitch mockups by Distorted Web.

- `/` chooser · `/link/` link page · `/one-page/` one-pager · `/full/` full site (Home, Menu, Events, Photos, Book)
- `/admin/` dashboard **demo** (edits save in the browser's localStorage and show on all three concepts)
- `/admin/live/` production editor (Decap CMS + Netlify Identity, edits `content/site.json`); moves to `/admin/` at launch
- `/logo/` three logo concepts

All products, flavors, photos, events and business info live in `content/site.json` and are rendered by `assets/js/site.js`.
Booking form uses Netlify Forms (`booking`).

Rebuild pages: `python3 tools/build.py && python3 tools/admin_page.py && python3 tools/logo_page.py && python3 tools/chooser.py`
