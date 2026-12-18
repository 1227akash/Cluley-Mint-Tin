# Cluley Mint Tin

A responsive five-flavour product demo built from the supplied Cluley reference. Open index.html or serve this folder with a static web server. No build step required.

Select a tin, swipe, scroll or use the arrow keys. The animation respects reduced motion. My tin tracks the current session only. There is no checkout, payment collection or fulfilment.

Artwork and embedded fonts come from the supplied reference. GSAP 3.12.5 is embedded in index.html with its license notice. Font licenses are in assets.

## Security and deployment

The HTML policy allows only the listed script and style hashes. All product artwork is local. The demo sends no analytics, stores no credentials and keeps the basket in memory. No order or payment data is submitted.

After reviewing edits to script or style blocks, update their SHA-384 values in both index.html and _headers. Run python check_policy.py before publishing. Preserve the exact HTML during deployment.

The optional _headers file requires a compatible HTTPS host. GitHub Pages does not process it. Confirm the actual response headers at the deployment URL before relying on framing protection, HSTS or permissions restrictions. Use a dedicated origin when stronger isolation from other sites on the same domain is needed.
