from __future__ import annotations

import argparse
from pathlib import Path
from typing import Iterable

import yaml
from jinja2 import Environment, FileSystemLoader, select_autoescape


BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
TEMPLATE_DIR = BASE_DIR / "templates"
OUTPUT_DIR = BASE_DIR / "output"


SUPPORTED_LANGS = ("pl", "en")
SUPPORTED_THEMES = ("corporate", "modern-it", "minimal-premium")


def load_cv(lang: str, theme: str) -> dict:
    data_path = DATA_DIR / f"szymon_{lang}.yml"
    if not data_path.exists():
        raise FileNotFoundError(f"Missing data file: {data_path}")
    data = yaml.safe_load(data_path.read_text(encoding="utf-8"))
    data["theme"] = theme
    return data


def render_html(cv: dict) -> str:
    env = Environment(
        loader=FileSystemLoader(TEMPLATE_DIR),
        autoescape=select_autoescape(("html", "xml")),
        trim_blocks=True,
        lstrip_blocks=True,
    )
    template = env.get_template("cv.html")
    return template.render(cv=cv)


def write_pdf(html: str, pdf_path: Path) -> bool:
    try:
        from weasyprint import HTML
    except Exception as exc:
        print(f"[WARN] WeasyPrint is not available, skipping PDF: {exc}")
        return False

    HTML(string=html, base_url=str(OUTPUT_DIR)).write_pdf(pdf_path)
    return True


def safe_theme_name(theme: str) -> str:
    return theme.replace("-", "_").upper()


def build(lang: str, theme: str, make_pdf: bool = True) -> None:
    cv = load_cv(lang, theme)
    html = render_html(cv)

    OUTPUT_DIR.mkdir(exist_ok=True)
    prefix = f"Szymon_Guja_CV_{lang.upper()}_{safe_theme_name(theme)}"
    html_path = OUTPUT_DIR / f"{prefix}.html"
    pdf_path = OUTPUT_DIR / f"{prefix}.pdf"

    html_path.write_text(html, encoding="utf-8")
    print(f"[OK] HTML: {html_path}")

    if make_pdf:
        if write_pdf(html, pdf_path):
            print(f"[OK] PDF:  {pdf_path}")
        else:
            print("[INFO] Open the HTML file in a browser and print/save it as PDF.")


def parse_langs(value: str) -> Iterable[str]:
    if value == "all":
        return SUPPORTED_LANGS
    if value not in SUPPORTED_LANGS:
        raise ValueError(f"Unsupported language: {value}. Use: pl, en or all.")
    return (value,)


def parse_themes(value: str) -> Iterable[str]:
    if value == "all":
        return SUPPORTED_THEMES
    if value not in SUPPORTED_THEMES:
        raise ValueError(
            f"Unsupported theme: {value}. Use: corporate, modern-it, minimal-premium or all."
        )
    return (value,)


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate Szymon Guja CV in HTML/PDF.")
    parser.add_argument("--lang", default="all", choices=("pl", "en", "all"), help="Language to generate.")
    parser.add_argument(
        "--theme",
        default="all",
        choices=("corporate", "modern-it", "minimal-premium", "all"),
        help="Visual theme to generate.",
    )
    parser.add_argument("--no-pdf", action="store_true", help="Generate only HTML files.")
    args = parser.parse_args()

    for theme in parse_themes(args.theme):
        for lang in parse_langs(args.lang):
            build(lang, theme, make_pdf=not args.no_pdf)


if __name__ == "__main__":
    main()
