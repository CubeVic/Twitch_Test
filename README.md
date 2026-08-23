# Selenium Page-Object Demo — Twitch UI Test

> Archived learning project: a UI test automation exercise built with Selenium and the Page Object Model, running against twitch.tv with mobile emulation.

## CI status: [![pre-commit.ci status](https://results.pre-commit.ci/badge/github/CubeVic/Twitch_Test/main.svg)](https://results.pre-commit.ci/latest/github/CubeVic/Twitch_Test/main)

## Made with: ![Python](https://img.shields.io/badge/Python-code-blueviolet?style=for-the-badge&logo=python&logoColor=white&color=9900FF) ![selenium](https://img.shields.io/badge/selenium-framework-blueviolet?style=for-the-badge&logo=selenium&logoColor=white&color=9900FF)

## What this demonstrates

- **Page Object Model** — element locators and page interactions isolated in `page_object.py`, so test steps stay readable and locator changes touch one file.
- **Mobile emulation** — runs as an iPhone XR via Chrome's device emulation (`devices.py`).
- **Separation of concerns** — test steps (`main.py`), test-case implementation (`TestDrive.py`), page objects, and helpers (`utils.py`) each live in their own module.
- **Tooling hygiene** — pre-commit hooks with CI, dependabot dependency updates.

## Project structure

* `page_object.py` — element locators and page-level actions (single point of change for UI updates).
* `utils.py` — helper functions not tied to a specific test case.
* `TestDrive.py` — test-case implementation: a class with the functions to execute the test steps.
* `main.py` — the test-case flow, step by step.
* `devices.py` — mobile emulation profiles.

## How to run

Requires:

* selenium>=4.3.0
* webdriver-manager>=3.8.0

```bash
poetry install
python main.py
```

## Test Case

1. Go to https://www.twitch.tv
2. Click the Search button.
3. Search for "Monster Hunter World".
4. Switch to the Channels tab.
5. Scroll down 3 times.
6. Look for "CervelloneRe"; if not found, choose a random channel.
7. Close the lightweight modal message.
8. If present, click "Start Watching" (Content Warning).
9. Wait 5 seconds.
10. Take a snapshot.

## ScreenCast

![ScreenCast](images/screencast.gif)


testing 