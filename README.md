# Portfolio OS 2.0 — David Fagbuyiro

An interactive iPad-style portfolio built with React, TypeScript, Vite, custom CSS, and Lucide icons.

## Included

- 12 working apps for biography, writing, projects, experience, résumé, toolkit, notes, creative work, contact, links, search, and settings.
- 11 selected published articles, including seven from Medium, plus Stream, ScrapingBee, and Twilio articles.
- Writing search, publisher filters, topic filters, sorting, and a browser-local saved reading list.
- Updated experience and résumé with AI Quality Analyst at Turing and Freelance Writer at Stream.
- Downloadable two-page PDF résumé and browser printing.
- Wallpaper preferences, reduced motion, keyboard search, focus handling, and mobile layouts.
- Complete editable source and a ready-built `dist` folder.

## Local development

Use Node.js 22 or newer.

```sh
npm ci
npm run dev
```

Open the local URL shown by Vite.

## Production build

```sh
npm run build
npm run preview
```

The build runs TypeScript checks and creates `dist`. `base: './'` supports hosting at a domain root or a GitHub Pages repository subpath. Navigation uses URL hashes, so no server rewrites are required.

## Push to GitHub

Extract the ZIP and run these commands inside `portfolio-os`, replacing YOUR_USERNAME:

```sh
git init
git add .
git commit -m "Add React Portfolio OS"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/portfolio-os.git
git push -u origin main
```

## Host on GitHub Pages

In your GitHub repository, open Settings > Pages and select **GitHub Actions** as the source. The included `.github/workflows/deploy.yml` installs dependencies, builds the app, and deploys `dist` whenever you push to `main`. If the first push happened before Pages was enabled, run the workflow manually from Actions.

Official guide: https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages

## Vercel, Netlify, or other hosting

For Git-based deployment, use `npm run build` as the build command and `dist` as the output directory. No environment variables or backend are required.

To host the already-built site without installing anything, upload the **contents of `dist`** to your static host. Do not host the source `index.html` directly: it imports TypeScript and requires the Vite development server or a production build.

## Customize

| File | Purpose |
| --- | --- |
| `src/data.ts` | Article links, experience, projects, and contact details |
| `src/main.tsx` | React components, app navigation, filters, and interactions |
| `src/styles.css` | iPad styling, responsive layout, and print styles |
| `public/david-fagbuyiro-resume.pdf` | Downloadable résumé |
| `scripts/generate_resume.py` | Optional PDF regeneration script |
| `vite.config.ts` | Portable relative asset paths and build settings |
| `.github/workflows/deploy.yml` | GitHub Pages deployment workflow |

To regenerate the PDF, install Python's `reportlab` package, then run `python scripts/generate_resume.py`. The script uses DejaVu Sans if available and falls back to Helvetica. Edit its résumé text alongside `src/data.ts` when updating work history. Rebuild after changing the PDF so it is copied into `dist`.

Medium article links are curated at build time, not fetched automatically. Bookmarks and appearance preferences remain in each visitor's browser. Contact buttons open the visitor's email application; they do not submit a form. Google Fonts requires a connection, with system font fallbacks.

## Content notes

The TCGplayer tutorial is published by **ScrapingBee**, not SearchAPI. The official Stream article and all Medium article links are included in `src/data.ts`.

Turing and Stream role dates were not supplied, so they are omitted instead of guessed. Other experience dates carry forward the supplied résumé. The PDF is an updated portfolio résumé; the original uploaded résumé is preserved.

## Validation

Production build and TypeScript check passed. Browser checks covered all 12 apps, article filtering, article search, saved-article persistence, résumé links, and a phone-sized layout. The generated PDF was rendered and visually reviewed.
