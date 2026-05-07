# Ibiza Party

## Description

Ibiza Party is a fictional festival web application created as a pedagogical reference project for a final-year student project at Holberton School.

The goal of this project is not to build a production-ready ticketing platform, but to provide a clear, simple and demonstrable example of a complete web project. It includes a modern landing page, a basic ticket reservation form, a Flask backend, and local JSON storage.

This project was designed to help define minimum expectations for a student project: clean structure, coherent visual identity, responsive interface, frontend/backend communication, and a functional user flow.

## Objectives

- Create a modern and immersive festival landing page.
- Build a simple ticket reservation form.
- Connect a frontend form to a Flask backend using `fetch`.
- Store submitted reservations in a local JSON file.
- Provide a clean project structure for pedagogical purposes.
- Define a minimum viable reference for a final-year student project.
- Keep the project simple, understandable and easy to demonstrate.

## Tech Stack

![HTML5 badge](https://img.shields.io/badge/HTML5-e34f26?logo=html5&logoColor=white&style=for-the-badge)
![CSS3 badge](https://img.shields.io/badge/CSS3-1572b6?logo=css&logoColor=white&style=for-the-badge)
![JavaScript badge](https://img.shields.io/badge/JAVASCRIPT-f7df1e?logo=javascript&logoColor=black&style=for-the-badge)
![Python badge](https://img.shields.io/badge/PYTHON-3776ab?logo=python&logoColor=white&style=for-the-badge)
![Flask badge](https://img.shields.io/badge/FLASK-000000?logo=flask&logoColor=white&style=for-the-badge)
![JSON badge](https://img.shields.io/badge/JSON-000000?logo=json&logoColor=white&style=for-the-badge)

## File Description

| **FILE**     | **DESCRIPTION**                                                   |
| :----------: | ----------------------------------------------------------------- |
| `assets`     | Contains the resources required for the repository.               |
| `backend`    | Contains the Flask backend and API logic.                         |
| `frontend`   | Contains the landing page, assets and frontend logic.             |
| `pytest.ini` | Pytest configuration file used for backend testing configuration. |
| `.gitignore` | Specifies files and folders ignored by Git.                       |
| `README.md`  | The README file you are currently reading 😉.                     |

## Installation & Usage

### Installation

1. Clone this repository:
    - Open your preferred Terminal.
    - Navigate to the directory where you want to clone the repository.
    - Run the following command:

```
git clone https://github.com/fchavonet/full_stack-ibiza_party.git
```

2. Open the cloned repository.

3. Open the `backend` folder :

```
cd backend
```

4. Create a virtual environment:

```
python3 -m venv venv
```

5. Activate the virtual environment:

```
source venv/bin/activate
```

> On Windows: venv\Scripts\activate.

6. Install dependencies:

```
pip install -r requirements.txt
```

7. Start the Flask server:

```
python app.py
```

8. Open the `frontend` folder in your file explorer.

### Usage

1. Open the landing page (`index.html`).

2. Discover the fictional Ibiza Party festival.

3. Click on the ticket reservation button.

4. Fill in the ticket form.

5. Submit the form.
- The frontend sends the reservation data to the Flask backend.
- A confirmation message is displayed when the reservation is successfully processed.

You can also test the frontend version of the project online by clicking [here](https://fchavonet.github.io/full_stack-ibiza_party/frontend/index.html).

<table align="center">
    <tr>
        <th align="center" style="text-align: center;">Desktop view</th>
        <th align="center" style="text-align: center;">Mobile view</th>
    </tr>
    <tr valign="top">
        <td align="center">
            <img width="100%" src="./assets/images/screenshots/desktop-screenshot.webp" alt="Desktop Screenshot">
        </td>
        <td align="center">
            <img width="100%" src="./assets/images/screenshots/mobile-screenshot.webp" alt="Mobile Screenshot">
        </td>
    </tr>
</table>

## What's Next?

- Improve form validation.
- Add clearer error handling.
- Add a simple reservations dashboard.
- Improve responsive design.
- Add ticket counters.
- Improve accessibility.
- Add more realistic project documentation.

## Thanks

- I would like to thank all those who participated or helped to carry out this project.

## Author(s)

**Fabien CHAVONET**
- GitHub: [@fchavonet](https://github.com/fchavonet)
