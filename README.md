# Purple Industries

[Change history](CHANGELOG.md) · [Portfolio](https://purpleindustriesai.github.io/) · [Project index](INDEX.md) · [Catalog data](docs/projects.json) · [Services](https://purpleindustriesai.github.io/#services)

Purple Industries builds custom software, AI assistants and websites. The portfolio connects examples of client work with public software, learning labs and practical engineering guides.

## Repository map

| Area | Contents |
| --- | --- |
| [Project index](INDEX.md) | Stable IDs, project links, categories, formats and tags |
| [Catalog](docs/projects.json) | Source for each project record |
| [Home template](scripts/home.html) | Introduction, service descriptions, company information and contact link |
| [Static site](docs/) | GitHub Pages source with generated HTML, search, fonts and artwork |
| [Build](scripts/build.py) | Generates the public index and Markdown directory |
| [Checks](scripts/check.py) | Checks generated files, local assets, category coverage, anchors and publication scope |
| [Layout checks](https://purpleindustriesai.github.io/tests/layout.html) | Review the live site at five widths and verify image loading and project counts |

## Updating the catalog

Add a unique project ID, title, category, icon, description, two tags, public URL and format to the catalog. Keep existing IDs stable. The four categories are AI tools, Automation, Learning and Websites. Verify each destination and distinguish previews from live services. Review changes in both generated indexes.

Run from the repository root with Python 3 and Node.js.

```sh
python3 scripts/build.py
python3 scripts/check.py
node --check docs/assets/site.js
```

GitHub Pages serves the docs directory on main. Search and category filtering run in the browser. The entire catalog and all service descriptions work without JavaScript. The site uses local fonts and artwork. Contact requests go to the company website.

## Credits

Purple Industries supplied the project work and business context. Codex, based on GPT 6, researched the public sources, wrote the website and checks, and prepared publication. The header, browser icon and link preview use the original assets from purpleindustries.us. Keep the wordmark in the header only. DM Sans is distributed under the [SIL Open Font License](docs/assets/fonts/OFL.txt).
