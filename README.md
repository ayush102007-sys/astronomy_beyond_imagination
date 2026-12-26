# 🌌 Astronomy Beyond Imagination

**Explore the universe. Discover celestial objects. Go beyond imagination.**

Astronomy Beyond Imagination is an educational astronomy website developed using Python, Flask, Jinja2, HTML, CSS, and JavaScript. It brings astronomy-related information, celestial images, upcoming events, and interactive sky exploration together in one place.

The project aims to make learning about the universe more accessible and engaging by allowing visitors to explore planets, stars, galaxies, nebulae, and other astronomical objects.

🔗 **Live Demo:** https://astronomy-beyond-imagination.onrender.com

---

## 🚀 Features

### 1. Cosmic Gallery
Explore a curated collection of astronomical objects organised into four categories:

- Planets
- Stars
- Galaxies
- Nebulae

Each object includes an image retrieved from NASA's Image and Video Library, helping visitors visually discover the universe.

### 2. Astronomical Object Information
Explore individual celestial objects through dedicated information pages containing descriptions and available scientific properties.

- Solar System objects use data from the Solar System OpenData API.
- Stars, galaxies, and nebulae use data from SpaceCatalog.
- Wikipedia REST API is used for object descriptions.

Available information depends on the object and the data returned by the external services.

### 3. Upcoming Astronomical Events
Discover upcoming celestial events and explore interesting astronomical occurrences.

- Event information sourced from SpaceCatalog.
- Event dates and times displayed in Indian Standard Time (IST).
- Helps visitors stay informed about upcoming opportunities to observe the sky.

### 4. Interactive Sky Map
Explore the night sky using an interactive sky map powered by **Aladin Lite**.

- Search for named astronomical objects.
- View the position of a selected object in the sky.
- Explore available catalogue information.
- Uses the ESA Sky DSS2 Colour survey as the sky background.

### 5. Informational Pages

The website also includes:

- About
- Privacy Policy
- Credits & Acknowledgements
- Disclaimer
- Contact Information

### 6. Responsive Design

The website is designed to provide a consistent browsing experience across desktop, tablet, and mobile devices.

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application framework |
| Jinja2 | Server-side HTML templating |
| HTML5 | Website structure |
| CSS3 | Styling and responsive layouts |
| JavaScript | Interactive sky map functionality |
| Requests | External API communication |
| python-dotenv | Environment variable management |
| Gunicorn | Production WSGI server |

## 🌐 APIs and External Services

Astronomy Beyond Imagination uses the following external services:

| Service | Purpose |
|---|---|
| NASA Image and Video Library | Astronomical images |
| SpaceCatalog API | Information about stars, galaxies, nebulae and other objects |
| Solar System OpenData API | Solar System object information |
| Wikipedia REST API | Object descriptions |
| Aladin Lite | Interactive sky map |
| ESA Sky DSS2 Colour | Sky survey imagery |

These services make it possible to combine astronomical images, scientific information, and interactive sky exploration within one website.

---

## 📁 Project Structure

```text
Astronomy-Beyond-Imagination/
│
├── app.py                  # Main Flask application
├── API.py                  # External API integrations
├── objects_list.py         # Curated gallery objects and property labels
├── requirements.txt        # Python dependencies
│
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── gallery.html
│   ├── info.html
│   ├── events.html
│   ├── map.html
│   └── ...                 # Other page templates
│
├── static/
│   ├── images/             # Website images
│   ├── js/
│   │   └── sky_map.js      # Sky map JavaScript
│   └── style.css           # Main stylesheet
│
└── .env                    # Local environment variables (not committed)
```

---

## ⚙️ Getting Started

Follow these steps to run the project locally.

### Prerequisites

Make sure you have installed:

- Python 3
- pip
- Git
- Internet connection for external astronomy services

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Navigate to the project directory:

```bash
cd Astronomy-Beyond-Imagination
```

### 2. Create a Virtual Environment

**Windows:**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the root directory.

Add the environment variables required by your application:

```dotenv
SECRET_KEY=your_random_secret_key
SOLAR_API_KEY=your_solar_system_api_key
```

Generate a secure Flask secret key using:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

Replace the example values with your actual credentials.

**Important:** Never upload your `.env` file or expose private API credentials on GitHub.

### 5. Run the Application

Start the Flask development server:

```bash
flask --app app run --debug
```

Open the local URL displayed in your terminal to explore the website.

For production deployment, use a production WSGI server such as Gunicorn:

```bash
gunicorn app:app
```

---

## 🔗 Application Routes

| Route | Description |
|---|---|
| `/` | Homepage |
| `/gallery` | Cosmic Gallery |
| `/info` | Astronomical object information |
| `/events` | Upcoming astronomical events |
| `/map` | Interactive sky map |
| `/sky_map` | JSON catalogue information for the selected sky object |
| `/about?page=privacy` | Privacy Policy |
| `/about?page=credits` | Credits & Acknowledgements |
| `/about?page=disclaimer` | Disclaimer |
| `/about?page=contact` | Contact Information |

**Gallery categories:**

- `planet` – Planets
- `star` – Stars
- `galaxy` – Galaxies
- `nebulae` – Nebulae

The gallery also accepts query parameters for category and object selection.

---

## ⚠️ Notes and Limitations

- The website relies on external APIs and astronomy services, so an internet connection is required for retrieving live information.
- External services may occasionally be unavailable or change their response formats.
- Some astronomical properties may not be available for every object.
- Images and scientific information are provided by their respective external sources.
- The accuracy and availability of information depend on the original data providers.

---

## 🙌 Credits & Acknowledgements

We sincerely acknowledge the organisations, developers, and communities whose resources make this project possible.

- **NASA** – Image and Video Library.
- **SpaceCatalog** – Astronomical object information.
- **Solar System OpenData** – Solar System data.
- **Wikipedia** – Object descriptions.
- **Centre de Données astronomiques de Strasbourg (CDS)** – Aladin Lite.
- **ESA Sky** – DSS2 Colour survey imagery.
- **Flask, Python and other open-source communities** – Development tools and documentation.

All third-party images, data, software, and services remain subject to their respective licences and terms of use.

---

## 📜 Disclaimer

Astronomy Beyond Imagination is an independent educational project developed for learning and exploration purposes.

It is not officially affiliated with, sponsored by, or endorsed by NASA, ESA, CDS, or any other external organisation mentioned in this repository.

---

## 🌠 Project Vision

The universe is vast, fascinating, and full of unanswered questions.

Through Astronomy Beyond Imagination, the goal is to make exploring space more interactive, encourage curiosity about astronomy, and bring the wonders of the universe closer to everyone.

**Explore. Learn. Discover. Stay Curious.** 🚀
