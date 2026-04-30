#!/usr/bin/env python3
from __future__ import annotations

import argparse
import shutil
from pathlib import Path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Prepare this Jeopardy web app for publishing with GitHub Pages."
    )
    parser.add_argument(
        "--site-file",
        default="index.html",
        help="Path to the main HTML file that should become the published site.",
    )
    parser.add_argument(
        "--publish-dir",
        default="docs",
        help="Folder GitHub Pages will publish from. Default: docs",
    )
    parser.add_argument(
        "--repo-name",
        default="your-repo-name",
        help="Repository name used in the generated instructions.",
    )
    parser.add_argument(
        "--owner",
        default="your-github-username",
        help="GitHub username or organization used in the generated instructions.",
    )
    return parser.parse_args()


def ensure_file_exists(path: Path) -> None:
    if not path.exists():
        raise FileNotFoundError(f"File not found: {path}")
    if not path.is_file():
        raise ValueError(f"Expected a file, got: {path}")


def write_text(path: Path, text: str) -> None:
    path.write_text(text, encoding="utf-8")


def copy_tree_if_exists(source: Path, target: Path) -> None:
    if not source.exists():
        return
    if target.exists():
        shutil.rmtree(target)
    shutil.copytree(source, target)


def build_publish_folder(site_file: Path, publish_dir: Path) -> None:
    publish_dir.mkdir(parents=True, exist_ok=True)

    target_index = publish_dir / "index.html"
    shutil.copy2(site_file, target_index)

    # Disables Jekyll processing so GitHub Pages serves files as-is.
    write_text(publish_dir / ".nojekyll", "")

    # Useful if someone opens a non-root route later.
    shutil.copy2(site_file, publish_dir / "404.html")

    # Copy static assets referenced by the page.
    copy_tree_if_exists(site_file.parent / "gifs", publish_dir / "gifs")


def build_readme(project_root: Path, publish_dir: Path, owner: str, repo_name: str) -> None:
    site_url = f"https://{owner}.github.io/{repo_name}/"
    text = f"""# Dasha in the City

Мобильная веб-версия игры «Своя игра» в стиле Sex and the City.

## Что уже готово

- Основной сайт для GitHub Pages лежит в папке `{publish_dir.name}/`
- Главная страница: `{publish_dir.name}/index.html`
- Резервная страница: `{publish_dir.name}/404.html`
- Файл `.nojekyll` добавлен, чтобы GitHub Pages отдавал сайт без лишней обработки

## Как опубликовать через GitHub Pages

1. Создай пустой репозиторий на GitHub с именем `{repo_name}`
2. Загрузи содержимое этой папки в репозиторий
3. Открой GitHub: `Settings -> Pages`
4. В разделе `Build and deployment` выбери:
   - `Source`: `Deploy from a branch`
   - `Branch`: `main`
   - `Folder`: `/docs`
5. Нажми `Save`
6. После публикации сайт будет доступен по адресу:
   `{site_url}`

## Команды для первого пуша

```bash
git init
git add .
git commit -m "Add Jeopardy web app"
git branch -M main
git remote add origin git@github.com:{owner}/{repo_name}.git
git push -u origin main
```

Если используешь HTTPS вместо SSH:

```bash
git remote add origin https://github.com/{owner}/{repo_name}.git
git push -u origin main
```
"""
    write_text(project_root / "README_GITHUB_PAGES.md", text)


def main() -> None:
    args = parse_args()
    project_root = Path(__file__).resolve().parent
    site_file = (project_root / args.site_file).resolve()
    publish_dir = (project_root / args.publish_dir).resolve()

    ensure_file_exists(site_file)
    build_publish_folder(site_file, publish_dir)
    build_readme(project_root, publish_dir, args.owner, args.repo_name)

    print("GitHub Pages bundle prepared successfully.")
    print(f"Main HTML: {site_file}")
    print(f"Publish folder: {publish_dir}")
    print(f"Next step: upload this project to https://github.com/{args.owner}/{args.repo_name}")
    print("Then enable Pages from the main branch and /docs folder.")


if __name__ == "__main__":
    main()
