# Retired city agent pages (2026-12-16)
Jesse found the 11 `/real-estate-agent-<city>` pages boring and redundant next to the city guides on the map.
Each address now forwards to `/neighborhoods/<city>` (see `vercel.json`). From Nov 16 to Dec 13, 2026 they had 0 Google clicks and 9 impressions.
To bring one back: move its file to `public/`, remove its redirect, add it to `public/sitemap.xml`.
