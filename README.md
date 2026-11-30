# Astronomy Beyond Imagination

Astronomy Beyond Imagination is an educational astronomy website built with
Flask, Jinja templates, HTML, CSS, and JavaScript. It lets visitors browse
celestial objects, read object facts, discover upcoming events, and explore
the sky with an interactive map.

## Features

- **Home page** with navigation to the main features.
- **Cosmic Gallery** with categories for planets, stars, galaxies, and nebulae.
  Gallery objects are selected from the project's curated object list, and
  their images are retrieved from NASA's Image and Video Library.
- **Object information pages** with a short description and available facts.
  Solar System objects use Solar System OpenData; stars, galaxies, and nebulae
  use SpaceCatalog.
- **Upcoming celestial events** sourced from SpaceCatalog, with event times
  displayed in India Standard Time (IST).
- **Interactive sky map** powered by Aladin Lite and the ESA Sky DSS2 Colour
  survey. Search a named object to view its position and available catalogue
  details.
- **Privacy, credits, disclaimer, and contact information pages.**
- Responsive layouts for desktop, tablet, and mobile screens.

## Technology

- Python and Flask
- Jinja2 templates
- HTML, CSS, and JavaScript
- `requests` for external API requests
- `python-dotenv` for loading local environment variables
- Gunicorn, included as a production WSGI server dependency
- External data and services:
  - NASA Image and Video Library
  - SpaceCatalog API
  - Solar System OpenData API
  - Wikipedia REST API
  - Aladin Lite
  - ESA Sky DSS2 Colour survey

## Project layout

```text
.
├── app.py                 # Flask routes and application
├── API.py                 # External API integrations
├── objects_list.py        # Gallery objects and catalogue property labels
├── requirements.txt       # Python dependencies
├── templates/             # Jinja HTML templates
├── static/
│   ├── images/            # Site images
│   ├── js/                # Sky map JavaScript
│   └── style.css          # Site styles
└── .env                   # Local environment variables (not committed)
```

## Getting started

### Requirements

- Python 3
- Internet access for the external astronomy services

### Install

Create and activate a virtual environment from the project directory.

**Windows PowerShell**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

**macOS or Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### Configure environment variables

Create a `.env` file in the project root:

```dotenv
SESSION_KEY=replace_with_a_long_random_secret
SOLAR_API_KEY=replace_with_your_solar_system_api_key
```

`SESSION_KEY` is Flask's secret key for signing session cookies. Generate a
random value, for example:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

`SOLAR_API_KEY` is read by the Solar System OpenData integration. Obtain and
use a key according to that service's current instructions. Keep real keys
private and do not commit `.env` to source control.

### Run locally

With the virtual environment activated:

```bash
flask --app app run --debug
```

Open the local address printed by Flask in your browser. The debug server is
for development only; use a production WSGI server for deployment. On a
supported platform, the included Gunicorn dependency can run the app with:

```bash
gunicorn app:app
```

## Routes

| Route | Purpose |
| --- | --- |
| `/` | Home page |
| `/gallery` | Gallery; accepts `cat_text` and `idx` query parameters to select a category |
| `/info?alt_text=...&image_url=...` | Details for a selected gallery object |
| `/events` | Upcoming celestial events |
| `/map?target=...` | Interactive sky map for a named target |
| `/sky_map?target=...` | JSON catalogue details used by the sky map |
| `/about?page=privacy` | Privacy policy |
| `/about?page=credits` | Credits and acknowledgements |
| `/about?page=disclaimer` | Disclaimer |
| `/about?page=contact` | Contact information |

Gallery categories are `planet`, `star`, `galaxy`, and `nebulae`, with indices
`0`, `1`, `2`, and `3`, respectively.

## Notes

- Gallery images and astronomy information depend on third-party services and
  require an internet connection.
- External services can change availability, response formats, and access
  requirements. Some site content may be unavailable when a service is down.
- The project is educational and is not affiliated with or endorsed by the
  third-party organizations and services it references.
