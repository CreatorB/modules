# Modules

Open learning modules by [Hasan B](https://github.com/CreatorB). The website and the PDFs are built from the same Markdown files.

| Module | Languages | Read online |
|---|---|---|
| ICT Module for Santri, Grades 7–12 | Indonesian, English | [creatorbe.github.io/modules/ict](https://creatorbe.github.io/modules/ict/) |

PDFs, complete or per grade, can be downloaded from the website.

## Contributing

Open a chapter on the website and choose **Edit this page**, or read [CONTRIBUTING.md](CONTRIBUTING.md). Contributions in either language are welcome. A good first task is replacing a `::: figure` placeholder with a real screenshot.

## Structure

| Path | Contents |
|---|---|
| `ict/id/`, `ict/en/` | Chapters, one Markdown file each, with matching file names in both languages |
| `ict/images/` | Images shared by both languages |
| `ict/module.yml` | Titles, grades, and interface text |
| `theme/` | Styles for the website and the PDFs |
| `tools/` | Builder |

## Building

Requires Python 3.12, Chrome, Chromium or Edge, and `pdftotext` (Poppler).

```bash
pip install -r requirements.txt
python tools/build.py            # website and PDFs in dist/
python tools/build.py --no-pdf   # website only
python tools/build.py --check    # validate the content
python -m unittest discover tests
```

## Publishing

Every push to `main` builds the site and sends the result to the `gh-pages` branch of `creatorbe/modules`, which serves it. This needs an SSH deploy key with write access to that repository, stored here as the `PAGES_DEPLOY_KEY` secret of the `pages` environment, limited to the `main` branch.

## License

- Module content in `ict/`: [CC BY-SA 4.0](LICENSE-CONTENT)
- Code in `tools/`, `tests/`, and `theme/`: [MIT](LICENSE)
- Fonts in `theme/font/`: their own licenses, included in that folder

Quoted Qur'an and hadith translations, product names, logos, and application screenshots belong to their respective owners and are not covered by these licenses.

The question bank and answer keys are for teachers only and are not part of this repository.
