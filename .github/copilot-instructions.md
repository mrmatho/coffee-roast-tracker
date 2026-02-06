# Copilot Instructions - Flask Example

## Project Overview

A small Flask web application for tracking coffee roasts. This is a CRUD (Create, Read, Update, Delete) application that uses CSV files for data persistence instead of a database.

The project is managed with `uv` (Python package manager) and uses Python 3.13.

## Architecture

- **Web Framework**: Flask
- **Data Storage**: CSV file (`data/roasts.csv`) - no database
- **Data Operations**: CRUD operations on coffee roast records
- **Templates**: Jinja2 templates in `templates/` folder
- **Static Files**: CSS, JS, and images in `static/` folder

This project uses **uv** instead of pip for dependency management:
- Dependencies are defined in `pyproject.toml`
- Lock file is managed in `uv.lock`
- To add dependencies: `uv add <package>`
- To sync dependencies: `uv sync`
- To run commands: `uv run <command>`

## Running the Application

```bash
uv run flask run
# or
uv run python app.py
```

## Key Files

- `app.py` - Flask application entry point
- `data/roasts.csv` - Coffee roast data (flat file database)
- `templates/` - Jinja2 HTML templates
- `static/` - Static assets (CSS, JS, images)
- `pyproject.toml` - Project metadata and dependencies
- `.python-version` - Specifies Python 3.13
