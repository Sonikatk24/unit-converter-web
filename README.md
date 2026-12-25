# Unit Converter

> Distance, temperature and weight converter.

## About

Converts km to miles, Celsius to Fahrenheit and kg to pounds.

## Features

- Kilometres to miles
- Celsius to Fahrenheit
- Kilograms to pounds

## Tech stack

HTML, CSS, JavaScript. Tests use Python, unittest and Playwright.

## Project structure

```text
unit-converter-web/
├── index.html
├── style.css
├── script.js
├── tests/test_app.py
├── requirements.txt
└── results/
```

## How to run

Open `index.html` in a browser.

To run the test:

```bash
pip install -r requirements.txt
playwright install chromium
python -m unittest discover -s tests -v
```

## Results

**Program output**

![Program output - screenshot](results/output-screenshot.png)

<details>
<summary>Test output</summary>

```text
test_app (test_app.AppTest.test_app) ... ok

----------------------------------------------------------------------
Ran 1 test in 0.793s

OK
```

</details>

## License

MIT
