# V.M.Health — Virtual Mental Wellbeing Platform

A multi-page web application prototype that brings everyday mental-wellbeing resources into one place. The project combines a browser-based interface for wellness content and mood tracking with a separate Python/Streamlit question-and-answer chatbot prototype.

> **Project status:** Academic / learning prototype. This repository demonstrates front-end pages and a separately run chatbot. It is not a production healthcare service.

## Project at a glance

| | |
|---|---|
| **Category** | Web application / digital wellbeing |
| **Status** | Prototype |
| **Front end** | HTML5, CSS3, JavaScript |
| **Chatbot prototype** | Python, Streamlit, LangChain, Groq integration |
| **Mood data** | Browser `localStorage` |
| **Entry point** | `index.html` |

*The repository and commit history on GitHub provide the project's creation and development timeline, so a year is intentionally not included in the repository name or repeated here.*

## Website preview

### Version 1.0

The following screenshots show the current published interface for version 1.0.

**Homepage**

![V.M.Health v1.0 homepage](https://raw.githubusercontent.com/ayush4259/V.M.Health/main/Shots/version1.0/Homepage%20preview%20v1.0.png)

**Landing page**

![V.M.Health v1.0 landing page](https://raw.githubusercontent.com/ayush4259/V.M.Health/main/Shots/version1.0/%20Landing%20Page%20Preview%20v1.0.png)

### Screenshot version history

Screenshots are organised by project version so that future redesigns can be viewed without replacing earlier previews.

| Version | Folder | Status |
|---|---|---|
| **v1.0** | `Shots/version1.0/` | Current published preview |
| **v2.0** | `Shots/version2.0/` | Reserved for a future major redesign |
| **v3.0** | `Shots/version3.0/` | Reserved for a later major redesign |

When a new major interface version is ready, add its screenshots to the matching folder and update this section so the latest version appears first. Keep older version folders as a visual history of the project.

## Overview

V.M.Health explores how a single web experience can make self-guided wellbeing resources easier to discover and use. The interface is organised into connected pages, while the chatbot is maintained as a separate Streamlit application under `Backend Dev/AI Bot/`.

The project is intended to demonstrate web development, client-side interaction, page organisation and an initial integration with a language-model-powered Q&A workflow.

## Features and modules

| Module | Current implementation |
|---|---|
| Landing page | Main entry point and navigation to platform sections |
| Mood tracker | Mood selection and dated notes stored in browser `localStorage` |
| Guided breathing | Animated breathing activity with inhale, hold and exhale phases |
| Self-help guide | Wellbeing information, tips and media resources |
| Q&A chatbot | Separate Streamlit app using LangChain and the ChatGroq integration |
| Supporting pages | About, services, contact, FAQ, login, registration, cart and payment-interface screens |

## Technology stack

**Web application**
- HTML5
- CSS3
- JavaScript
- Browser `localStorage`

**Chatbot prototype**
- Python
- Streamlit
- LangChain
- `langchain-groq`
- `python-dotenv`

## Repository structure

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
├── Shots/
│   └── version1.0/
│       ├── Homepage preview v1.0.png
│       └── Landing page preview v1.0.png
├── Home.gif
└── supporting HTML, CSS, JavaScript and media files
```

## Run locally

### 1. Web application

1. Clone the repository:
   ```bash
   git clone https://github.com/ayush4259/V.M.Health.git
   ```
2. Open the `V.M.Health` folder in Visual Studio Code.
3. Open `index.html` using the Live Server extension, or open the file directly in a browser.
4. Use the site navigation to explore the available pages.

Some pages may load external fonts, icons, images or scripts and therefore require an internet connection.

### 2. Chatbot prototype

The chatbot is a separate Python application. From the repository root, create and activate a virtual environment.

**Windows PowerShell**
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**macOS / Linux**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies and launch Streamlit:

```bash
pip install -r "Backend Dev/AI Bot/Requirement.txt"
streamlit run "Backend Dev/AI Bot/app.py"
```

The chatbot source uses the ChatGroq integration and offers model selection in its sidebar. Its API-key configuration should be checked against the installed LangChain/Groq package version before use; the current interface labels the key field as an OpenAI API key, so provider configuration may need adjustment.

**Security:** Supply credentials locally. Never commit API keys, passwords, tokens, or a `.env` file to the repository.

## Implementation notes and scope

- Mood entries are stored in the current browser through `localStorage`; they are not synchronised to a remote account or database.
- The chatbot runs independently from the website and requires a separate Python environment and valid provider configuration.
- Login, registration, cart, payment and service pages are interface demonstrations. Their presence does not establish production authentication, payment processing, appointment booking or secure server-side data handling.
- The project is a learning prototype, not a medical service, diagnostic tool or substitute for qualified mental-health care.

## Roadmap

- Refine responsive layouts, accessibility and cross-browser behaviour.
- Improve project structure and reuse shared interface components.
- Validate and document chatbot API configuration.
- Add automated checks and clearer local setup instructions.
- If the project is extended beyond a prototype, design secure server-side authentication, privacy controls and data storage before handling personal wellbeing information.

## Author

**Ayush Srivastava**  
GitHub: [@ayush4259](https://github.com/ayush4259)

---

Feedback and suggestions are welcome.
