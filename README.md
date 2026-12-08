# Kadeem Alexander Portfolio

Portfolio and gallery for kadeem.nyc. Project copy and assets are declared in `projects.py`. Page templates live in `build.py`, styles and scripts in `dist`, and initial gallery data in `gallery-media/gallery.json`.

Run `python3 build_worker.py` to generate the pages and the deployable Sites Worker at `dist/server/index.js`. The worker preserves the portfolio’s existing routes and serves the gallery image library and owner editor.

The owner signs in at `/gallery/manage/`. Uploads start as drafts and are stored in the Sites R2 binding `BUCKET`. Publishing and hiding take effect on the public gallery. Trash offers an undo path before permanent gallery removal. Case study images are managed separately. The worker uses `GALLERY_OWNER_EMAIL` as a hosted secret for owner authorization.

The site uses system sans-serif and monospaced typography and the original Greyfold wordmark. Descriptions identify prototypes and distinguish CAD, renderings, and simplified illustrations. OTO image credits and licensing links appear on its project page and in the gallery viewer.
