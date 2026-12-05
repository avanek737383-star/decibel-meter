# decibel-meter

Private backup of the Decibel Meter service that runs on the home server
(NUC, `/home/avanek/decibel-meter`, OpenRC service `decibel-meter`). A
persistent, ad-free Web Audio dB SPL meter served over Tailscale HTTPS.
Built December 3, 2026, alongside PaceRadar and the GPS Speedometer HUD.

## Files

- `server.py` — the Python service (serves the page)
- `index.html` — the single-page web UI (Web Audio meter)
- `decibel-meter.initd` — the OpenRC service definition (installed at
  `/etc/init.d/decibel-meter` on the server)

## NOT in this repo (by design)

- `server.log`, `server-error.log` — runtime logs; they live only on the
  server.

## Audit note

Both code files were scanned for embedded credentials before pushing
(Dec 5, 2026): none found — the service uses no API keys, tokens, or
config files. Production code on the server remains the source of truth;
this repo is a safety copy, not a deploy source.
