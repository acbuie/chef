from pathlib import Path

import yaml
from recipe_scrapers import scrape_me


def load_urls(path: Path) -> str:
    """Get URLs from `recipes.yaml`."""

    # TODO: Test..
    # ensure path exists
    # ensure file contents are valid
    with open(path, "r") as f:
        yaml_contents = yaml.safe_load(f)
    return yaml_contents


def main():
    # url = "https://www.allrecipes.com/recipe/158968/spinach-and-feta-turkey-burgers/"
    # html = urlopen(url).read().decode("utf-8")  # retrieves the recipe webpage HTML
    # scraper = scrape_html(html, org_url=url)

    scraper = scrape_me(
        "https://www.allrecipes.com/recipe/158968/spinach-and-feta-turkey-burgers/"
    )

    print(scraper.to_json())


if __name__ == "__main__":
    main()
