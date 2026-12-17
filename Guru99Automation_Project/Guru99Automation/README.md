# Guru99 Bank Selenium Automation Framework

Framework built to cover the five test cases in the supplied SDET capstone brief.

## Technology
- Python
- Selenium WebDriver
- Pytest
- Page Object Model (POM)
- OpenPyXL
- python-dotenv

## Project structure
```text
Guru99Automation/
├── Pages/
│   ├── login_page.py
│   └── home_page.py
├── Tests/
│   ├── test_login_title.py
│   ├── test_login_ui.py
│   ├── test_login_functionality.py
│   └── test_home_page.py
├── Utilities/
│   ├── config_reader.py
│   └── excel_utils.py
├── TestData/
│   └── TestData.xlsx
├── conftest.py
├── config.env
├── pytest.ini
└── requirements.txt
```

## 1. Install Python dependencies
Open a terminal in this project folder and run:

```bash
python -m venv .venv
```

Windows PowerShell:
```powershell
.venv\Scripts\Activate.ps1
```

Windows Command Prompt:
```bat
.venv\Scripts\activate
```

Install packages:
```bash
python -m pip install -r requirements.txt
```

Selenium 4.6+ includes Selenium Manager, which normally obtains the compatible browser driver automatically. Keep Chrome or Edge installed and updated.

## 2. Generate your own Guru99 credentials
1. Open https://demo.guru99.com/V4/
2. Scroll to **Steps To Generate Access**.
3. Click **here**, enter your email address and submit.
4. Use the credentials delivered by Guru99. The assignment says to create and store only one valid credential.

Do not put credentials in source code or share them in screenshots.

## 3. Enter credentials in Excel
Open `TestData/TestData.xlsx`:
- Cell A1: `UserID`
- Cell B1: `Password`
- Enter your generated UserID in A2.
- Enter your generated Password in B2.
- Save the workbook.

The framework reads this single row using the static method `ExcelUtils.get_login_credentials()`.

## 4. Configuration
Open `config.env`. Change:
```env
BROWSER=chrome
```
to `BROWSER=edge` to run on Edge.

The URL and expected page titles are also configured in this file. Tests read these values at runtime; they are not hardcoded in the test methods.

## 5. Run the tests
Run all tests:
```bash
pytest
```

Run a specific test module:
```bash
pytest Tests/test_login_title.py
```

Run with visible print output (if added):
```bash
pytest -v -s
```

## Test case mapping
- TC-1: `test_login_title.py` — login page title.
- TC-2: `test_login_ui.py` — UserID, Password, LOGIN and RESET elements.
- TC-3: `test_login_functionality.py` — Excel credentials, field population and successful navigation.
- TC-4: `test_home_page.py::test_home_page_title` — manager home page title.
- TC-5: `test_home_page.py::test_home_page_required_links` — Manager and New Customer links.

## Important notes
- TC-3, TC-4 and TC-5 require a currently valid Guru99 credential in Excel.
- Guru99 states that generated credentials are time-limited. Generate fresh credentials if they expire.
- Browser tests require an internet connection and a supported installed browser.
- The site is an external demo application; availability, page markup and generated credentials can change. If a test fails, inspect the actual browser page and update locators only after confirming the page's current markup.
