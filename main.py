"""E-commerce Content Automation - starter implementation.

Generates structured product content (title, description, benefit
bullets, SEO slug and meta description) from a few product inputs,
using plain Python templates and no external dependencies. This is
the foundation for a future AI-powered version.
"""

import argparse
import re
import unicodedata


def slugify(text):
    """Convert text into an SEO-friendly URL slug."""
    normalized = unicodedata.normalize("NFKD", text)
    ascii_text = normalized.encode("ascii", "ignore").decode("ascii")
    slug = re.sub(r"[^a-z0-9]+", "-", ascii_text.lower())
    return slug.strip("-")


def generate_content(name, audience, benefit, features):
    """Generate product content from basic product inputs."""
    feature_list = [item.strip() for item in features.split(",") if item.strip()]
    description = (
        f"Meet {name}, made for {audience}. It {benefit}, "
        "so you can enjoy the result without the hassle."
    )
    meta_description = f"{name}: {benefit}. Shop now and see the difference."
    lines = [
        f"# {name}",
        "",
        description,
        "",
        "## Benefits",
    ]
    lines.extend(f"- {feature.capitalize()}" for feature in feature_list)
    lines.extend([
        "",
        f"SEO slug: {slugify(name)}",
        f"Meta description: {meta_description[:160]}",
    ])
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Generate e-commerce product content.")
    parser.add_argument("--name", default="Pet Hair Remover")
    parser.add_argument("--audience", default="pet owners")
    parser.add_argument("--benefit", default="removes pet hair in seconds")
    parser.add_argument(
        "--features",
        default="reusable, no refills needed, works on sofas and clothes",
    )
    args = parser.parse_args()
    print(generate_content(args.name, args.audience, args.benefit, args.features))


if __name__ == "__main__":
    main()
