

# PyScan — TCP Network Port Scanner

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Flet](https://img.shields.io/badge/Flet-1.2.2-green)
![Platform](https://img.shields.io/badge/Platform-Windows-lightgrey)
![License](https://img.shields.io/badge/License-MIT-yellow)

PyScan is a Python-based TCP network port scanner with a desktop graphical user interface built using Flet.

It helps users inspect TCP port availability, identify commonly associated services, monitor scan progress, manage scan history, and export scan reports.

## Features

- TCP connection-based port scanning.
- IP address and hostname resolution.
- Configurable start and end port ranges.
- Adjustable connection timeout.
- Concurrent asynchronous scanning.
- Live scan progress and statistics.
- Open, closed, and filtered port classification.
- Persistent scan history using JSON.
- Delete individual scan records.
- Clear all scan history.
- Restore previous scan results.
- Generate detailed TXT reports.
- Export scan results to CSV.
- Desktop GUI built with Flet.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Flet | Desktop graphical interface |
| asyncio | Asynchronous port scanning |
| socket | Hostname and IP resolution |
| JSON | Scan history storage |
| CSV | Report export |
| FilePicker | Report saving |

## Project Structure

```text
PyScan/
│
├── app.py
├── scanner.py
├── scan_history.json
├── requirements.txt
├── README.md
├── LICENSE
├── SECURITY.md
├── CONTRIBUTING.md
├── .gitignore
│
└── .github/
    └── workflows/
        └── python-check.yml
```

The `scan_history.json` file is generated locally when the application runs. It is excluded from Git.

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/PyScan.git
cd PyScan
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
python app.py
```

You can also run it through Flet:

```bash
flet app.py
```

## How to Use

1. Launch PyScan.
2. Enter an authorized IP address or hostname.
3. Set the starting and ending TCP ports.
4. Configure the connection timeout.
5. Select Start Scan.
6. Monitor live scanning progress and results.
7. Select a previous scan from the history panel to view it again.
8. Export the report as TXT or CSV.
9. Delete individual records or clear all history when required.

## Scan Reports

PyScan supports two report formats:

### TXT Report

Contains:
- Scan identification
- Target information
- Resolved IP address
- Start and end time
- Scan duration
- Port statistics
- Detailed port status
- Open port summary

### CSV Report

Contains structured port-level information that can be opened in spreadsheet applications.

## Technical Scope

PyScan currently implements TCP connection-based scanning.

It is an educational network utility and is not intended to replace Nmap or professional network security assessment tools.

Service names are mapped using commonly assigned port numbers. The application does not independently verify service banners or identify operating system versions.

## Security and Responsible Use

Only scan systems that you own or have explicit authorization to test.

Do not use this software for unauthorized network scanning or activities that violate applicable laws or organizational policies.

## Future Improvements

- Service banner detection.
- PDF report generation.
- Scan scheduling.
- Advanced network diagnostics.
- Improved scan analytics.
- Unit and integration testing.
- Application packaging for Windows.

## License

This project is licensed under the MIT License.

See the [LICENSE](LICENSE) file for details.

## Author

**Sanket Kajale**

GitHub: https://github.com/YOUR_USERNAME
