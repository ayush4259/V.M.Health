# V.M.Health — Virtual Mental Wellbeing Platform

A multi-page web application prototype focused on making everyday mental-wellbeing resources easier to explore through a single digital interface. V.M.Health brings together self-guided content, mood journaling, breathing activities and an AI-powered question-and-answer chatbot.

> **Project status:** Academic / learning prototype. The repository contains front-end interface pages and a separate Streamlit chatbot prototype. Authentication, payments, therapy bookings and other service-style screens should be treated as interface demonstrations unless independently connected to production services.

## Project Overview

V.M.Health is organised as a collection of connected pages built primarily with **HTML, CSS and JavaScript**. The experience is designed around accessible navigation and interactive wellness resources, with a separate Python-based chatbot application.

The main entry point is `index.html`.

## Key Modules

| Module | Description |
|---|---|
| Main landing page | Introduces the platform and provides navigation to its sections. |
| Mood tracker | Lets a user select a mood, add a dated note and review entries stored in the browser's `localStorage`. |
| Guided breathing activity | Provides an animated breathing cycle with inhale, hold and exhale phases. |
| Self-help guide | Presents wellbeing information, tips and embedded media resources. |
| AI Q&A chatbot | A separate Streamlit application using LangChain and Groq model integration. |
| Supporting pages | Includes About, Services, Contact, FAQ, login, registration, cart and payment-interface pages. |

## Technology Stack

**Web interface**
- HTML5
- CSS3
- JavaScript
- Browser `localStorage` for mood-entry persistence

**Chatbot prototype**
- Python
- Streamlit
- LangChain
- LangChain Groq integration
- python-dotenv

## Repository Structure

```text
V.M.Health/
├── index.html
├── index.css
├── index.js
├── Mood Tracker.html
├── Game 1 Breathin Tech.html
├── Self-Help Guide.html
├── Backend Dev/
│   └── AI Bot/
│       ├── app.py
│       └── Requirement.txt
├── Home.gif
└── ... supporting HTML, CSS, JavaScript and media files
```

## Getting Started

### 1. Run the website

1. Clone or download this repository.
2. Open the project folder in Visual Studio Code.
3. Open `index.html` with the **Live Server** extension, or open the file directly in a browser.
4. Use the navigation menu to explore the available pages.

Some pages load external fonts, icons, images or scripts, so an internet connection may be required for those resources.

### 2. Run the chatbot prototype

Use Python 3 and run the following commands from the repository root:

```bash
python -m venv .venv
```

Activate the environment:

**Windows PowerShell**
```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux**
```bash
source .venv/bin/activate
```

Install the listed dependencies and launch Streamlit:

```bash
pip install -r "Backend Dev/AI Bot/Requirement.txt"
streamlit run "Backend Dev/AI Bot/app.py"
```

The chatbot code reads `LANGCHAIN_API_KEY` from the environment and prompts for a model API key in its sidebar. Add the required value to a local `.env` file where appropriate. **Never commit API keys, passwords or your `.env` file.**

## Implementation Notes

- Mood entries are stored in the current browser using `localStorage`; they are not synchronised to a server.
- The chatbot is a separate Streamlit application and requires its own Python environment and API configuration.
- Login, registration, payment, cart and service pages are present in the repository, but their presence does not imply production-ready authentication, payment processing, appointment booking or data security.
- This project is a learning prototype and is not a substitute for diagnosis, emergency assistance or professional mental-health care.

## Future Improvements

- Consolidate page assets into a clearer component and directory structure.
- Add tested server-side authentication and secure data storage.
- Integrate real appointment workflows and payment processing through trusted providers.
- Improve accessibility, responsive behaviour and automated testing.
- Add clear privacy controls and deployment documentation.

## Author

**Ayush Srivastava**  
GitHub: [@ayush4259](https://github.com/ayush4259)

---

If you explore the project, feedback and suggestions are welcome.
