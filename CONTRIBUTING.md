# Contributing

Thanks for helping. Corrections matter most: this guide is only useful if it is right.

## Report a mistake

Open a [correction issue](https://github.com/ashishpatel26/agentic-ai-visual-guide/issues/new?template=correction.yml) with the topic name, what is wrong, and a source if you have one.

## Suggest a topic

Open a [topic request](https://github.com/ashishpatel26/agentic-ai-visual-guide/issues/new?template=topic.yml). A good topic fits on one page and can be explained with one picture.

## Pull requests

You can edit `README.md`, `CONTRIBUTING.md` and `scripts/` directly.

Please do not edit `parts/`, `images/`, `glossary.md`, `interview-questions.md` or the topic list in `README.md`. They are generated from the PDF, so manual changes would be overwritten. Open an issue instead.

To rebuild the generated files and check every local link, install [uv](https://docs.astral.sh/uv/) and run:

```bash
uv run scripts/animate.py   # animated banner and cards
uv run scripts/build.py     # pages, pictures and link check
```

By contributing, you agree that your work is shared under [CC BY 4.0](LICENSE).
