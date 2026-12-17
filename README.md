# E-commerce Content Automation

AI automation for e-commerce product and marketing content workflows, built with Python.

## Overview

E-commerce Content Automation is a starter project for generating structured product and marketing content for online stores — product descriptions, benefit bullets, SEO slugs, and meta descriptions — from a few product inputs. It is part of a broader practice of building websites with AI-assisted coding and automating repetitive processes.

## Current status

Early starter implementation. `main.py` currently generates content from templates using plain Python with no external dependencies. It is the foundation for a future AI-powered version that drafts and refines content with an LLM.

## What it does today

- Generates a product title, short description, and benefit bullets from product inputs
- Creates an SEO-friendly URL slug from the product name
- Creates a meta description for search results
- Runs from the command line with customizable product name, audience, benefit, and features

## How to run

```bash
python main.py
```

Or with your own product:

```bash
python main.py --name "Pet Hair Remover" --audience "pet owners" --benefit "removes pet hair in seconds" --features "reusable, no refills needed, works on sofas and clothes"
```

## Project structure

```text
.
├── main.py    # Template-based content generator (starter implementation)
└── README.md
```

## Roadmap

- [ ] LLM-powered drafting and rewriting of product descriptions
- [ ] Batch generation from CSV product lists
- [ ] SEO keyword suggestions and content scoring
- [ ] Social media captions and ad copy variations
- [ ] Portuguese and English output

## Author

Built by [Nicolas Araújo](https://github.com/devniczin) — AI Website Builder & Automation Specialist.

- Website: [pawzioshop.com](https://www.pawzioshop.com)
- Email: [araujosfcontato@gmail.com](mailto:araujosfcontato@gmail.com)
- LinkedIn: [linkedin.com/in/nicolasaraujocc](https://www.linkedin.com/in/nicolasaraujocc/)


## Input / Process / Output

- **Input:** A product, the problem it solves, and its main benefit.
- **Process:** Template assembly that fills the inputs into fixed content templates.
- **Output:** A hook, caption, hashtags, and cover text, flagged `review_required` for human review before publishing.

## Limitations

- Template-based only — wording follows the fixed templates.
- Hashtags are fixed, not researched or trending.
- No API integration; nothing is published automatically.
