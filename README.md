\# Selenium Web Testing Suite



\[!\[Selenium Automated Tests](https://github.com/fingolfin-23/selenium-web-testing-suite/actions/workflows/selenium-tests.yml/badge.svg)](https://github.com/fingolfin-23/selenium-web-testing-suite/actions/workflows/selenium-tests.yml)



\## Overview



An automated web testing project built using Python, Selenium and Pytest. The project validates login functionality, generates HTML test reports and integrates continuous testing through GitHub Actions.



\## Technologies



\- Python 3.14

\- Selenium WebDriver

\- Pytest

\- Pytest HTML

\- Google Chrome

\- Git and GitHub

\- GitHub Actions



\## Features



\- Automated browser testing

\- Data-driven login tests

\- Independent browser sessions

\- Headless browser execution

\- Explicit waits

\- Failure screenshot capture in the standalone script

\- Automated HTML test reporting

\- Continuous integration



\## Test Cases



| ID | Scenario | Expected Result |

|---|---|---|

| TC001 | Valid credentials | Access granted |

| TC002 | Invalid password | Access denied |

| TC003 | Invalid username | Access denied |

| TC004 | Empty credentials | Access denied |



\## Installation



Clone the repository:



```bash

git clone https://github.com/fingolfin-23/selenium-web-testing-suite.git

cd selenium-web-testing-suite

```



Create and activate a virtual environment on Windows:



```cmd

python -m venv .venv

.venv\\Scripts\\activate

```



Install dependencies:



```bash

pip install -r requirements.txt

```



\## Running Tests



```bash

python -m pytest test\_login.py -v

```



\## Generate HTML Report



```bash

python -m pytest test\_login.py -v --html=report.html --self-contained-html

```



Open `report.html` in a browser to view the results.



\## Continuous Integration



GitHub Actions automatically executes the test suite on pushes and pull requests targeting the main branch. Tests can also be triggered manually.



HTML reports are available as downloadable workflow artifacts.



\## Project Structure



```text

selenium-web-testing-suite/

├── .github/

│   └── workflows/

│       └── selenium-tests.yml

├── .gitignore

├── main.py

├── test\_login.py

├── requirements.txt

└── README.md

```



\## Test Environment



The project uses the public demonstration website:



https://the-internet.herokuapp.com/login



The current Pytest suite validates login access and redirects. It does not perform comprehensive security testing or validate individual rejection messages.



\## Author



Eloi Dal Khan Khual



Computer Science Student | Web Development | Automation | Software Testing

