# Portfolio Website (GitHub Pages)

This folder (`docs/`) is the portfolio website. It is plain static HTML
and CSS — no build step, no framework, no JavaScript, no external fonts
or CDNs, so it works offline and loads the same everywhere.

## Files

- `index.html` — the whole site: hero, About, the 7 projects, skills,
  certifications, contact.
- `styles.css` — all styling. Dark theme, responsive, system font stack.

## Enabling it

1. On GitHub, open the `Cybersecurity-Engineering-Portfolio` repository.
2. Go to **Settings > Pages**.
3. Under **Build and deployment**, set **Source** to **Deploy from a branch**.
4. Set **Branch** to `main` and **Folder** to `/docs`.
5. Save. GitHub publishes the site at
   `https://mizanurhtx.github.io/Cybersecurity-Engineering-Portfolio/`
   (usually within a minute or two).

## Updating it

Edit `index.html` / `styles.css` and push. GitHub Pages rebuilds
automatically on every push to `main`. Keep every claim on the site
verifiable in the linked repositories — no invented features, test
counts, or results. The SOC Operations Dashboard card is marked
"In progress" until that repository is finished.
