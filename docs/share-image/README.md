# Link preview (share) image

Facebook, LinkedIn, Slack, iMessage and X show `assets/img/share/maplewing-press-share-1200x630.jpg`
when someone shares any maplewingpress.com page. The tags live in `_includes/social-meta.html`,
which both layouts include, so every page gets them.

- Size: 1200 x 630 px JPG, under 100 KB.
- Remake it: `python3 docs/share-image/make_share_image.py` (needs Pillow, the brand kit logo
  and Atkinson Hyperlegible; paths are at the top of the script).
- A page can use its own picture by adding `share_image: /path/to/image-1200x630.jpg` to its front matter.
- After a change, paste the page into https://developers.facebook.com/tools/debug/ and press
  "Scrape Again", and into https://www.linkedin.com/post-inspector/ so they drop the old preview.
- If you change the picture, give it a new file name, so the apps can't show a cached old copy.
