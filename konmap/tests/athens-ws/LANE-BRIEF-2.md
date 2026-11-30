# Wave 2 addendum (read after LANE-BRIEF.md; this overrides it where they differ)

- **Hard cap:** all lanes together get ~200 WebSearch calls per turn. Your quota is **exactly 15 searches, ≥ 7 in
  Greek** — do not exceed 15 (others need the rest). Then keep working with WebFetch on URLs your searches returned:
  fetch the richest list-style pages and mine every fitting name (snowball). Fetches are not capped the same way.
- If a fetch hangs on a permission prompt, skip that URL and move on (Wikipedia pages have been timing out; prefer
  el.wikipedia via search snippets, municipal sites, blogs, news).
- **No duplicates of wave 1:** before writing, you may grep the wave-1 files for your zone
  (`konmap/tests/athens-ws/finds/<zone>-A.md` and `-B.md`) — grep names only (e.g. `grep -o '^| [0-9]* | [^|]*' file`),
  don't read them whole. Add only places not already there; if you add a new detail to an existing place, put it under
  "Extra details for wave-1 rows" at the bottom.
- Output file: `konmap/tests/athens-ws/finds/<your-lane-id>.md`, same table and endings as LANE-BRIEF.md. In
  cross-zone lanes add a `Zone` column value at the start of the "Place / address" cell (centre, inner, piraeus, west,
  south, east, north, mountains, attica).
- Saturation note per theme still required (with 15 searches it will usually be "no" — say what is left).
