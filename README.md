<div align="center">

<img src="assets/flow.svg" alt="ClassWeave workflow" width="100%">

# ClassWeave

**Check a weekly school timetable for overlapping sessions and turn a clean schedule into an iCalendar file.**

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB) ![Dependencies](https://img.shields.io/badge/dependencies-none-16A34A) ![License](https://img.shields.io/badge/license-MIT-8b9cfb)

</div>

## Why it exists

A timetable can look correct while still containing two lessons at the same time. ClassWeave checks overlaps before exporting a calendar.

## Features

- Read CSV with day, start, end, subject and optional room columns.
- Detect overlapping sessions on the same day and report both source rows.
- Export validated sessions as recurring iCalendar events.
- No calendar account, network access or third-party library is required.

## Quick start

Python 3.10 or newer. Python standard library only.

~~~bash
python3 main.py timetable.csv
python3 main.py timetable.csv --ics classes.ics
~~~

Run `python3 main.py --help` for the command reference.

## Tests

~~~bash
python3 -m unittest discover -s tests -v
~~~

## Project layout

- `main.py` — command-line application.
- `tests/test_main.py` — regression tests using temporary or in-memory data.
- `assets/flow.svg` — animated workflow graphic.
- `LICENSE` — MIT.

## Privacy

All records stay in local files or a local SQLite database. No network connection or API key is required.

## Contributing

Include a small reproducible test case with bug reports and run the test suite before opening a pull request.

## License

MIT. See [LICENSE](LICENSE).
